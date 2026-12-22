#!/usr/bin/env python3
"""Find the design handoff for a YaleSites development PR or ticket.

A feature is a parent issue with one sub-issue per phase (UX, Design, Development, QA, ...),
and a big Development phase can have one-repo pieces under it. A dev PR links one of those
tickets, and the mockups it should match sit on the feature's Design (and UX) phase, which the
dev ticket often does not link. This walks up from the PR's ticket to the feature, finds the
Design and UX phase children, and reads their handoff: mockup images, attached files, the
spec's TL;DR, and the handoff comment.

    python3 find_handoff.py component-library-twig#919           # a PR
    python3 find_handoff.py --issue YaleSites-Internal#2567      # a ticket
    python3 find_handoff.py yalesites-project#1912 --markdown    # the brief section
    python3 find_handoff.py component-library-twig#919 --fetch DIR  # also download mockups

Prints JSON (or, with --markdown, the brief's "Design handoff" section). With --fetch DIR it
also downloads every mockup into DIR (images as they are, a zip opened for its images only) and
lists them under `fetched`, so the review board can show them beside the PR. Uses the REST API
only (`gh api`), so it does not spend the GraphQL budget other agents share.

Exit codes: 0 when the lookup ran, whether or not a handoff was found (`status` is `found` or
`none`; no parent or no Design phase is a normal state). 2 on bad arguments. 3 when GitHub could
not be read (rate limit, auth, a 5xx): then `status` is `error`, and the caller must say the
lookup failed, never "no design handoff found".
"""

import json
import os
import re
import subprocess
import sys
from urllib.parse import urlsplit

ORG = "yalesites-org"
ISSUE_REPO = "YaleSites-Internal"
MAX_LEVELS = 4  # piece -> Development phase -> feature, with room for one more

PHASES = ("design", "ux")
# `<Feature>: Design` is the phase-child title. Older features used a `Design: <what>` or
# `[Design] <what>` prefix instead, so both forms count.
PHASE_TITLES = {
    "design": re.compile(r":\s*design\s*$|^\s*(?:design:|\[design\])", re.I),
    "ux": re.compile(r":\s*ux\s*$|^\s*(?:ux:|\[ux\])", re.I),
}

AGENT_BLOCK = re.compile(r"<!--\s*yalesites:agent(.*?)-->", re.S)
ISSUE_LINK = re.compile(r"github\.com/yalesites-org/(YaleSites-Internal|yale-ui-cl)/issues/(\d+)", re.I)
# A closing keyword ("Closes <link>", "Fixes #12") names the ticket the PR closes, which beats
# any other ticket the body happens to mention first.
CLOSING = r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+"
CLOSING_LINK = re.compile(CLOSING + r"(?:\[[^\]]*\]\()?\S*?" + ISSUE_LINK.pattern, re.I)
CLOSING_REF = re.compile(CLOSING + r"(?:yalesites-org/)?(YaleSites-Internal|yale-ui-cl)?#(\d+)\b", re.I)
# "Does not close <link>" or "won't fix #12" is not a closing reference.
NEGATED = re.compile(r"(?:\bnot|n't)\s*$", re.I)
MAX_MEMBER_BYTES = 50 * 1024 * 1024  # one file inside a handoff zip
MAX_ZIP_BYTES = 200 * 1024 * 1024  # everything unpacked from one zip
NOT_FOUND = re.compile(r"\(HTTP 404\)")
HEADING_NUMBER = re.compile(r"^#+\s*\[#?(\d+)\b", re.M)
TITLE_NUMBER = re.compile(r"^\s*#?(\d+)\s*[:\s]")
MD_IMAGE = re.compile(r"!\[[^\]]*\]\((\S+?)(?:\s+\"[^\"]*\")?\)")
HTML_IMAGE = re.compile(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", re.I)
MD_LINK = re.compile(r"(?<!!)\[([^\]]*)\]\((\S+?)\)")
BARE_URL = re.compile(r"https?://[^\s)\]>\"']+")
FILE_URL = re.compile(r"github\.com/user-attachments/files/|\.(zip|pdf|fig|sketch|xd)(\?|$)", re.I)
DESIGN_URL = re.compile(r"figma\.com/|claude\.ai/design|/raw/screenshots/|\.html(\?|$)", re.I)
TLDR = re.compile(r"\*\*TL;DR:?\*\*:?\s*(.+)")


class GitHubError(Exception):
    pass


def gh_get(path, paginate=False):
    """GET a REST path. Returns parsed JSON, None on 404, raises GitHubError otherwise."""
    cmd = ["gh", "api", path] + (["--paginate", "--slurp"] if paginate else [])
    run = subprocess.run(cmd, capture_output=True, text=True)
    if run.returncode != 0:
        msg = (run.stderr or run.stdout).strip()
        if NOT_FOUND.search(msg):  # gh prints "gh: Not Found (HTTP 404)"; match the status, not any "404"
            return None
        raise GitHubError(msg.splitlines()[0] if msg else f"gh api {path} failed")
    data = json.loads(run.stdout or "null")
    if paginate and isinstance(data, list):
        return [item for page in data for item in (page or [])]
    return data


# ---- parsing (pure, tested) ----


def agent_block(body):
    """The `key: value` lines of the closing yalesites:agent block, as a dict."""
    found = AGENT_BLOCK.findall(body or "")
    if not found:
        return {}
    out = {}
    for line in found[-1].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            out[key.strip().lower()] = value.strip()
    return out


def parse_ref(text, default_repo=ISSUE_REPO):
    """`owner/repo#N`, `repo#N`, or `#N`/`N` -> (repo, N). None if it is not a ref."""
    m = re.match(r"^\s*(?:(?:[\w.-]+/)?([\w.-]+))?#?(\d+)\s*$", text or "")
    if not m:
        return None
    return (m.group(1) or default_repo, int(m.group(2)))


def closing_match(pattern, body):
    """The first match of a closing-keyword pattern that is not negated ("does not close")."""
    for m in pattern.finditer(body or ""):
        if not NEGATED.search((body or "")[:m.start()]):
            return m
    return None


def linked_issue(pr_repo, title, body):
    """The dev ticket a PR names: the ticket it closes (a closing keyword before a link or a
    `#N` ref), then the first issue link in the body, then a `## [#NNNN` heading, then a leading
    number in the title. UICL PRs default to yale-ui-cl issues. GitHub reads a bare `Fixes #N`
    as an issue in the PR's own repo, so a bare `#N` counts only on a yale-ui-cl PR, where the
    PR's repo is also the ticket repo; elsewhere it falls through to the link, heading and title."""
    default = "yale-ui-cl" if pr_repo == "yale-ui-cl" else ISSUE_REPO
    m = closing_match(CLOSING_LINK, body)
    if m:
        return (m.group(1) if m.group(1).lower() != "yalesites-internal" else ISSUE_REPO, int(m.group(2)))
    for m in CLOSING_REF.finditer(body or ""):
        if NEGATED.search((body or "")[:m.start()]):
            continue
        repo = m.group(1)
        if repo:
            return (ISSUE_REPO if repo.lower() == "yalesites-internal" else repo, int(m.group(2)))
        if pr_repo == "yale-ui-cl":
            return ("yale-ui-cl", int(m.group(2)))
    m = ISSUE_LINK.search(body or "")
    if m:
        return (m.group(1) if m.group(1).lower() != "yalesites-internal" else ISSUE_REPO, int(m.group(2)))
    m = HEADING_NUMBER.search(body or "") or TITLE_NUMBER.match(title or "")
    if m:
        return (default, int(m.group(1)))
    return None


def phase_of(issue):
    """'design', 'ux', or None for one sub-issue: the machine block's phase line, then the title."""
    phase = agent_block(issue.get("body")).get("phase", "").lower()
    if phase in PHASES:
        return phase
    if phase:  # some other phase key; the title does not override it
        return None
    for key, pattern in PHASE_TITLES.items():
        if pattern.search(issue.get("title") or ""):
            return key
    return None


def media(text):
    """Images, attached files, and design links in one markdown body, in order, no repeats."""
    images, files, links = [], [], []
    for url in MD_IMAGE.findall(text or "") + HTML_IMAGE.findall(text or ""):
        if url not in images:
            images.append(url)
    for label, url in MD_LINK.findall(text or ""):
        if url in images:
            continue
        if FILE_URL.search(url) and url not in [f["url"] for f in files]:
            files.append({"name": label or url.rsplit("/", 1)[-1], "url": url})
        elif DESIGN_URL.search(url) and url not in links:
            links.append(url)
    for url in BARE_URL.findall(text or ""):
        if url in images or url in links or url in [f["url"] for f in files]:
            continue
        if FILE_URL.search(url):
            files.append({"name": url.rsplit("/", 1)[-1], "url": url})
        elif DESIGN_URL.search(url):
            links.append(url)
    return images, files, links


def tldr(body):
    m = TLDR.search(body or "")
    return m.group(1).strip() if m else ""


def read_handoff(issue, comments):
    """What a Design or UX phase ticket hands off: spec TL;DR, handoff comment, all media.
    The handoff comment is the last one that mentions the handoff and carries a TL;DR or media,
    so a later question about the handoff does not win; with none of those, the last mention."""
    handoff = [c for c in comments if re.search(r"\bhand-?off\b", c.get("body") or "", re.I)]
    substantial = [c for c in handoff if tldr(c.get("body")) or any(media(c.get("body")))]
    handoff = substantial or handoff
    images, files, links = media(issue.get("body"))
    for c in comments:
        i, f, l = media(c.get("body"))
        images += [x for x in i if x not in images]
        files += [x for x in f if x["url"] not in [y["url"] for y in files]]
        links += [x for x in l if x not in links]
    last = handoff[-1] if handoff else None
    return {
        "spec": tldr(issue.get("body")),
        "handoffComment": {"url": last["html_url"], "author": last["user"]["login"], "at": last["created_at"],
                           "tldr": tldr(last["body"])} if last else None,
        "images": images,
        "files": files,
        "links": links,
    }


# ---- the walk ----


def ref(repo, number):
    return f"{ORG}/{repo}#{number}"


def parent_of(repo, issue):
    """The native sub-issue parent, else the machine block's `parent:` line."""
    native = gh_get(f"repos/{ORG}/{repo}/issues/{issue['number']}/parent")
    if native:
        return (native["repository_url"].rsplit("/", 1)[-1], native["number"])
    line = agent_block(issue.get("body")).get("parent")
    return parse_ref(line, repo) if line else None


def find(start_repo, start_number, via=None):
    chain = []
    repo, number = start_repo, start_number
    issue = gh_get(f"repos/{ORG}/{repo}/issues/{number}")
    if issue is None:
        return {"status": "none", "reason": f"{ref(repo, number)} not found", "chain": [], "phases": []}
    devticket = {"ref": ref(repo, number), "title": issue["title"], "url": issue["html_url"]}
    seen = {(repo, number)}
    for _ in range(MAX_LEVELS):
        up = parent_of(repo, issue)
        if not up or up in seen:
            break
        seen.add(up)
        repo, number = up
        issue = gh_get(f"repos/{ORG}/{repo}/issues/{number}")
        if issue is None:
            break
        chain.append({"ref": ref(repo, number), "title": issue["title"], "url": issue["html_url"]})
        children = gh_get(f"repos/{ORG}/{repo}/issues/{number}/sub_issues?per_page=100", paginate=True) or []
        phases = []
        for child in children:
            key = phase_of(child)
            if not key:
                continue
            child_repo = child["repository_url"].rsplit("/", 1)[-1]
            comments = gh_get(f"repos/{ORG}/{child_repo}/issues/{child['number']}/comments?per_page=100",
                              paginate=True) or []
            phases.append({
                "phase": key, "ref": ref(child_repo, child["number"]), "title": child["title"],
                "state": child["state"], "url": child["html_url"], **read_handoff(child, comments),
            })
        if phases:
            phases.sort(key=lambda p: PHASES.index(p["phase"]))
            return {"status": "found", "pr": via, "devTicket": devticket, "chain": chain,
                    "feature": chain[-1], "phases": phases}
    reason = "the ticket has no parent feature" if not chain else \
        f"no Design or UX phase under {chain[-1]['ref']} or any ticket above it"
    return {"status": "none", "pr": via, "devTicket": devticket, "chain": chain, "reason": reason, "phases": []}


def short(r):
    return r.replace(f"{ORG}/", "")


def markdown(result):
    """The brief's "Design handoff" section body. The producer adds what the PR covers."""
    if result["status"] == "error":
        return f"Lookup failed: {result['reason']}. Not checked; see **Not checked here**."
    if result["status"] == "none":
        path = " -> ".join(short(c["ref"]) for c in result.get("chain") or [])
        return f"No design handoff found: {result['reason']}" + (f" (walked {path})." if path else ".")
    lines = []
    path = " -> ".join([short(result["devTicket"]["ref"])] + [short(c["ref"]) for c in result["chain"]])
    lines.append(f"- **Found via:** {path}")
    for p in result["phases"]:
        lines.append(f"- **{p['phase'].upper() if p['phase'] == 'ux' else 'Design'}:** "
                     f"[{p['ref']}]({p['url']}), {p['title']} ({p['state']})")
        if p["spec"]:
            lines.append(f"  - Spec: {p['spec']}")
        if p["handoffComment"]:
            hc = p["handoffComment"]
            lines.append(f"  - Handoff comment: {hc['url']} ({hc['author']}, {hc['at'][:10]})")
        for i, url in enumerate(p["images"], 1):
            lines.append(f"  - Mockup {i}: {url}")
        for f in p["files"]:
            lines.append(f"  - File: [{f['name']}]({f['url']})")
        for url in p["links"]:
            lines.append(f"  - Link: {url}")
        if not (p["images"] or p["files"] or p["links"]):
            lines.append("  - No mockups attached; the spec text is the handoff.")
    lines.append("- **What it covers in this PR:** {producer fills in}")
    return "\n".join(lines)


TOKEN_HOSTS = ("github.com",)
TOKEN_HOST_SUFFIXES = (".githubusercontent.com",)


def sends_token(url):
    """Whether `download` may send the gh token with this URL: https to github.com (uploaded
    attachments live under github.com/user-attachments) or a *.githubusercontent.com host only.
    A link in a ticket can point anywhere, and the token must never reach an outside host."""
    parts = urlsplit(url)
    host = (parts.hostname or "").lower()
    return parts.scheme == "https" and (host in TOKEN_HOSTS or host.endswith(TOKEN_HOST_SUFFIXES))


RAW_BRANCH = re.compile(r"^https://github\.com/(yalesites-org/[\w.-]+)/raw/([^/]+)/(.+?)(?:\?.*)?$")
IMAGE_EXT = re.compile(r"\.(png|jpe?g|gif|webp|svg)$", re.I)


def safe_name(text):
    return re.sub(r"[^\w.-]+", "-", text).strip("-")[:120] or "file"


def download(url, dest):
    """Fetch one private-repo file. A `/raw/<ref>/<path>` link goes through the contents API
    (the github.com raw URL 404s without a browser session); anything else, such as an
    uploaded attachment, through curl. The gh token is sent only to GitHub hosts (see
    `sends_token`), and curl drops it on the redirect to the storage host. Anything that is not
    https, such as a `file://` link, is refused, so it is never copied into the output folder."""
    if urlsplit(url).scheme != "https":
        return False
    m = RAW_BRANCH.match(url)
    if m:
        repo, gitref, path = m.groups()
        cmd = ["gh", "api", "-H", "Accept: application/vnd.github.raw",
               f"repos/{repo}/contents/{path}?ref={gitref}"]
        run = subprocess.run(cmd, capture_output=True)
        if run.returncode == 0:
            with open(dest, "wb") as f:
                f.write(run.stdout)
            return True
        return False
    config = ""
    if sends_token(url):
        token = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
        config = f'header = "Authorization: token {token}"\n' if token else ""
    run = subprocess.run(["curl", "-sSfL", "--proto", "=https", "--proto-redir", "=https", "-K", "-",
                          "-o", dest, url], input=config, text=True,
                         capture_output=True)
    return run.returncode == 0


def unzip(zip_path, out_dir):
    """Unpack a handoff zip into out_dir, keeping its folders (an HTML mockup loads its scripts
    and icons by relative path). Members that would land outside out_dir, and macOS metadata,
    are skipped, as is any member over MAX_MEMBER_BYTES; unpacking stops once MAX_ZIP_BYTES
    have been written. Sizes are counted as bytes are copied, not trusted from the zip's
    header. Returns the relative paths written."""
    import zipfile
    root = os.path.realpath(out_dir)
    written = []
    total = 0
    with zipfile.ZipFile(zip_path) as z:
        for info in z.infolist():
            name = info.filename
            if info.is_dir() or "__MACOSX" in name or os.path.basename(name).startswith("."):
                continue
            dest = os.path.realpath(os.path.join(root, name))
            if not dest.startswith(root + os.sep):
                continue
            if info.file_size > MAX_MEMBER_BYTES or total + info.file_size > MAX_ZIP_BYTES:
                continue
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            size, ok = 0, True
            with z.open(info) as src, open(dest, "wb") as dst:
                while chunk := src.read(1024 * 1024):
                    size += len(chunk)
                    if size > MAX_MEMBER_BYTES or total + size > MAX_ZIP_BYTES:
                        ok = False
                        break
                    dst.write(chunk)
            if not ok:
                os.remove(dest)
                continue
            total += size
            written.append(os.path.relpath(dest, root))
    return written


def kind_of(rel):
    """How the board uses one unpacked file: `image` as is, `html` to screenshot, `spec` to read.
    Icons and support files are left out: they are parts of a mockup, not mockups."""
    low = rel.lower()
    parts = low.split(os.sep)
    if any(p in ("icons", "icon", "fonts", "node_modules") for p in parts[:-1]):
        return None
    if re.search(r"\.(png|jpe?g|gif|webp)$", low):
        return "image"
    if low.endswith((".html", ".htm")):
        return "html"
    if os.path.basename(low) in ("readme.md", "handoff.md", "spec.md"):
        return "spec"
    return None


def fetch(result, out_dir):
    """Download every handoff mockup into out_dir for the review board. Inline images are saved
    as they are. A zip is unpacked into its own folder; its images, HTML mockups (to screenshot
    in Playwright), and README spec are listed. Returns the manifest: one entry per file, with
    `file` relative to out_dir (None when the download failed) and its `kind`."""
    os.makedirs(out_dir, exist_ok=True)
    manifest = []
    for p in result.get("phases") or []:
        tag = "handoff-" + p["ref"].rsplit("#", 1)[-1]
        for n, url in enumerate(p["images"], 1):
            ext = (IMAGE_EXT.search(url.split("?")[0]) or [None, "png"])[1]
            stem = safe_name(url.split("?")[0].rsplit("/", 1)[-1].rsplit(".", 1)[0])
            name = f"{tag}-{n:02d}-{stem}.{ext}"
            ok = download(url, os.path.join(out_dir, name))
            manifest.append({"phase": p["ref"], "url": url, "kind": "image", "file": name if ok else None})
        for f in p["files"]:
            is_zip = f["name"].lower().endswith(".zip") or f["url"].lower().split("?")[0].endswith(".zip")
            if not is_zip:
                manifest.append({"phase": p["ref"], "url": f["url"], "kind": "link", "file": None})
                continue
            stem = safe_name(f["name"].rsplit(".", 1)[0])
            zip_path = os.path.join(out_dir, f"{tag}-{stem}.zip")
            folder = f"{tag}-{stem}"
            if not download(f["url"], zip_path):
                manifest.append({"phase": p["ref"], "url": f["url"], "kind": "zip", "file": None})
                continue
            try:
                for rel in unzip(zip_path, os.path.join(out_dir, folder)):
                    kind = kind_of(rel)
                    if kind:
                        manifest.append({"phase": p["ref"], "url": f["url"], "kind": kind,
                                         "file": os.path.join(folder, rel)})
            except Exception:  # zipfile.BadZipFile and friends: keep what was downloaded
                manifest.append({"phase": p["ref"], "url": f["url"], "kind": "zip",
                                 "file": os.path.basename(zip_path)})
                continue
            os.remove(zip_path)
    return manifest


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description="Find the design handoff for a YaleSites dev PR or ticket.")
    ap.add_argument("target", help="repo#N for a PR (component-library-twig#919), or a ticket with --issue")
    ap.add_argument("--issue", action="store_true", help="the target is a ticket, not a PR")
    ap.add_argument("--markdown", action="store_true", help="print the brief's Design handoff section")
    ap.add_argument("--fetch", metavar="DIR", help="also download the mockups into DIR for the review board")
    try:
        opts = ap.parse_args(argv)
    except SystemExit:
        return 2
    target = parse_ref(opts.target, None)
    if not target or not target[0]:
        print(f"not a repo#number ref: {opts.target}", file=sys.stderr)
        return 2
    repo, number = target
    try:
        if opts.issue:
            result = find(repo, number)
        else:
            pr = gh_get(f"repos/{ORG}/{repo}/pulls/{number}")
            if pr is None:
                raise GitHubError(f"PR {ref(repo, number)} not found")
            issue = linked_issue(repo, pr["title"], pr["body"])
            if not issue:
                result = {"status": "none", "pr": ref(repo, number), "chain": [], "phases": [],
                          "reason": "the PR links no ticket"}
            else:
                result = find(*issue, via=ref(repo, number))
    except GitHubError as e:
        result = {"status": "error", "reason": str(e), "phases": []}
    if opts.fetch and result["status"] == "found":
        result["fetched"] = fetch(result, opts.fetch)
    print(markdown(result) if opts.markdown else json.dumps(result, indent=2))
    return 3 if result["status"] == "error" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
