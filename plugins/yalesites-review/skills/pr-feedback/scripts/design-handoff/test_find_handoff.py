#!/usr/bin/env python3
"""Tests for the design handoff lookup: parsing, the walk up to the feature, and the fetch."""

import io
import os
import tempfile
import unittest
import zipfile
from unittest import mock

import find_handoff as fh

INTERNAL = "https://api.github.com/repos/yalesites-org/YaleSites-Internal"


def issue(number, title, body="", state="open"):
    return {
        "number": number, "title": title, "body": body, "state": state,
        "html_url": f"https://github.com/yalesites-org/YaleSites-Internal/issues/{number}",
        "repository_url": INTERNAL,
    }


def comment(body, n=1):
    return {"body": body, "html_url": f"https://example.test/c{n}", "user": {"login": "miketullo95"},
            "created_at": "2026-11-13T03:07:11Z"}


class Parsing(unittest.TestCase):
    def test_agent_block_reads_the_last_block(self):
        body = "text\n<!-- yalesites:agent\nphase: design\nparent: yalesites-org/YaleSites-Internal#618\n-->"
        self.assertEqual(fh.agent_block(body), {"phase": "design", "parent": "yalesites-org/YaleSites-Internal#618"})
        self.assertEqual(fh.agent_block("no block"), {})

    def test_parse_ref_forms(self):
        self.assertEqual(fh.parse_ref("yalesites-org/YaleSites-Internal#2034"), ("YaleSites-Internal", 2034))
        self.assertEqual(fh.parse_ref("component-library-twig#919", None), ("component-library-twig", 919))
        self.assertEqual(fh.parse_ref("#12"), ("YaleSites-Internal", 12))
        self.assertIsNone(fh.parse_ref("not a ref"))

    def test_linked_issue_prefers_the_body_link(self):
        body = "## [2567: Timeline](https://github.com/yalesites-org/YaleSites-Internal/issues/2567)\nsee #2568"
        self.assertEqual(fh.linked_issue("component-library-twig", "2567: x", body), ("YaleSites-Internal", 2567))

    def test_linked_issue_prefers_the_ticket_the_pr_closes(self):
        body = ("Related: https://github.com/yalesites-org/YaleSites-Internal/issues/100\n"
                "Closes https://github.com/yalesites-org/YaleSites-Internal/issues/2567")
        self.assertEqual(fh.linked_issue("atomic", "t", body), ("YaleSites-Internal", 2567))
        body = "See https://github.com/yalesites-org/YaleSites-Internal/issues/100\n\nFixes #42"
        self.assertEqual(fh.linked_issue("yale-ui-cl", "t", body), ("yale-ui-cl", 42))
        body = "See #100. Resolves yalesites-org/YaleSites-Internal#2034"
        self.assertEqual(fh.linked_issue("atomic", "t", body), ("YaleSites-Internal", 2034))

    def test_a_bare_ref_counts_only_on_a_uicl_pr(self):
        # GitHub reads a bare "Fixes #123" as an issue in the PR's own repo, not YaleSites-Internal.
        body = "Fixes #123"
        self.assertIsNone(fh.linked_issue("yalesites-project", "chore: bump", body))
        self.assertEqual(fh.linked_issue("yalesites-project", "2567: Timeline", body), ("YaleSites-Internal", 2567))
        self.assertEqual(fh.linked_issue("component-library-twig", "t",
                                         "Fixes #123\nhttps://github.com/yalesites-org/YaleSites-Internal/issues/2567"),
                         ("YaleSites-Internal", 2567))
        self.assertEqual(fh.linked_issue("yale-ui-cl", "t", body), ("yale-ui-cl", 123))

    def test_a_negated_closing_keyword_is_not_a_close(self):
        body = ("Does not close https://github.com/yalesites-org/YaleSites-Internal/issues/100\n"
                "Closes https://github.com/yalesites-org/YaleSites-Internal/issues/2567")
        self.assertEqual(fh.linked_issue("atomic", "t", body), ("YaleSites-Internal", 2567))
        self.assertIsNone(fh.linked_issue("atomic", "t", "This doesn't fix YaleSites-Internal#100"))

    def test_linked_issue_falls_back_to_heading_then_title(self):
        self.assertEqual(fh.linked_issue("atomic", "t", "## [#1704 :: Title]"), ("YaleSites-Internal", 1704))
        self.assertEqual(fh.linked_issue("atomic", "1707: Office Hours", ""), ("YaleSites-Internal", 1707))
        self.assertEqual(fh.linked_issue("yale-ui-cl", "42: Button", ""), ("yale-ui-cl", 42))
        self.assertIsNone(fh.linked_issue("atomic", "chore: bump", "no ticket"))

    def test_phase_from_machine_block_beats_title(self):
        self.assertEqual(fh.phase_of(issue(1, "Anything", "<!-- yalesites:agent\nphase: design\n-->")), "design")
        self.assertIsNone(fh.phase_of(issue(1, "Timeline: Design", "<!-- yalesites:agent\nphase: qa\n-->")))

    def test_phase_from_title_suffix_and_old_prefix(self):
        self.assertEqual(fh.phase_of(issue(1, "Timeline block: Design")), "design")
        self.assertEqual(fh.phase_of(issue(1, "Animation: UX")), "ux")
        self.assertEqual(fh.phase_of(issue(1, "Design: Office Hours Block: Table Layout Variations")), "design")
        self.assertEqual(fh.phase_of(issue(1, "[Design] AI Tester results view")), "design")
        self.assertIsNone(fh.phase_of(issue(1, "Design tokens: Point hardcoded blues at the tokens")))
        self.assertIsNone(fh.phase_of(issue(1, "Timeline block: Development")))

    def test_media_sorts_images_files_and_links(self):
        body = (
            '![vertical](https://github.com/yalesites-org/YaleSites-Internal/raw/abc/2033/a.png)\n'
            '<img src="https://github.com/user-attachments/assets/xyz" width="400">\n'
            '[mockups.zip](https://github.com/user-attachments/files/1/mockups.zip)\n'
            'Figma: https://www.figma.com/file/abc and [the PR](https://github.com/o/r/pull/1)'
        )
        images, files, links = fh.media(body)
        self.assertEqual(len(images), 2)
        self.assertEqual(files, [{"name": "mockups.zip", "url": "https://github.com/user-attachments/files/1/mockups.zip"}])
        self.assertEqual(links, ["https://www.figma.com/file/abc"])

    def test_read_handoff_takes_the_last_handoff_comment(self):
        got = fh.read_handoff(
            issue(2033, "Timeline block: Design", "**TL;DR:** Design the Timeline block."),
            [comment("early note", 1), comment("**TL;DR:** The handoff is below.", 2), comment("thanks", 3)],
        )
        self.assertEqual(got["spec"], "Design the Timeline block.")
        self.assertEqual(got["handoffComment"]["url"], "https://example.test/c2")
        self.assertEqual(got["handoffComment"]["tldr"], "The handoff is below.")

    def test_a_later_question_about_the_handoff_does_not_win(self):
        got = fh.read_handoff(
            issue(2033, "Timeline block: Design"),
            [comment("**TL;DR:** The handoff is below.", 1), comment("Is the handoff final?", 2)],
        )
        self.assertEqual(got["handoffComment"]["url"], "https://example.test/c1")

    def test_kind_of(self):
        self.assertEqual(fh.kind_of("mockups/01-vertical.png"), "image")
        self.assertEqual(fh.kind_of("Hours Table.dc.html"), "html")
        self.assertEqual(fh.kind_of("handoff/README.md"), "spec")
        self.assertIsNone(fh.kind_of("images/icons/clock.svg"))
        self.assertIsNone(fh.kind_of("images/icons/clock.png"))
        self.assertIsNone(fh.kind_of("support.js"))


def fake_github(tree):
    """A gh_get stand-in over a dict of REST path -> response (missing paths are 404s)."""
    def get(path, paginate=False):
        return tree.get(path.split("?")[0])
    return get


class Walk(unittest.TestCase):
    """A dev piece under a Development phase under a feature: the shape of the Timeline block."""

    def tree(self, with_design=True):
        base = "repos/yalesites-org/YaleSites-Internal/issues"
        design = issue(2033, "Timeline block: Design",
                       "**TL;DR:** Design it.\n<!-- yalesites:agent\nphase: design\nparent: yalesites-org/YaleSites-Internal#618\n-->",
                       "closed")
        children = [issue(2034, "Timeline block: Development"), issue(2035, "Timeline block: QA")]
        if with_design:
            children.insert(0, design)
        return {
            f"{base}/2567": issue(2567, "Timeline Dev piece", "<!-- yalesites:agent\nparent: yalesites-org/YaleSites-Internal#2034\n-->"),
            f"{base}/2567/parent": None,  # no native parent: the machine block's parent line is used
            f"{base}/2034": issue(2034, "Timeline block: Development"),
            f"{base}/2034/parent": issue(618, "Feature: Timeline block"),
            f"{base}/2034/sub_issues": [issue(2567, "Timeline Dev piece")],
            f"{base}/618": issue(618, "Feature: Timeline block"),
            f"{base}/618/parent": None,
            f"{base}/618/sub_issues": children,
            f"{base}/2033/comments": [comment("**TL;DR:** Handoff below.\n![v](https://github.com/yalesites-org/YaleSites-Internal/raw/abc/a.png)")],
        }

    def test_walks_two_levels_to_the_design_phase(self):
        with mock.patch.object(fh, "gh_get", fake_github(self.tree())):
            got = fh.find("YaleSites-Internal", 2567, via="yalesites-org/component-library-twig#919")
        self.assertEqual(got["status"], "found")
        self.assertEqual([c["ref"] for c in got["chain"]],
                         ["yalesites-org/YaleSites-Internal#2034", "yalesites-org/YaleSites-Internal#618"])
        self.assertEqual(got["phases"][0]["ref"], "yalesites-org/YaleSites-Internal#2033")
        self.assertEqual(len(got["phases"][0]["images"]), 1)
        self.assertIn("2567 -> YaleSites-Internal#2034 -> YaleSites-Internal#618", fh.markdown(got))

    def test_no_design_phase_is_a_normal_none(self):
        with mock.patch.object(fh, "gh_get", fake_github(self.tree(with_design=False))):
            got = fh.find("YaleSites-Internal", 2567)
        self.assertEqual(got["status"], "none")
        self.assertIn("no Design or UX phase", got["reason"])
        self.assertTrue(fh.markdown(got).startswith("No design handoff found"))

    def test_no_parent_is_a_normal_none(self):
        tree = {"repos/yalesites-org/YaleSites-Internal/issues/9": issue(9, "Bug: something")}
        with mock.patch.object(fh, "gh_get", fake_github(tree)):
            got = fh.find("YaleSites-Internal", 9)
        self.assertEqual((got["status"], got["reason"]), ("none", "the ticket has no parent feature"))

    def test_a_github_failure_is_an_error_not_a_none(self):
        def broken(path, paginate=False):
            raise fh.GitHubError("API rate limit exceeded")
        with mock.patch.object(fh, "gh_get", broken), mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            code = fh.main(["component-library-twig#919"])
        self.assertEqual(code, 3)
        self.assertIn('"status": "error"', out.getvalue())
        self.assertTrue(fh.markdown({"status": "error", "reason": "x"}).startswith("Lookup failed"))

    def test_bad_arguments_exit_2(self):
        with mock.patch("sys.stderr", new_callable=io.StringIO):
            self.assertEqual(fh.main([]), 2)
            self.assertEqual(fh.main(["not-a-ref"]), 2)


class Download(unittest.TestCase):
    def test_token_only_goes_to_github_hosts(self):
        for url in ("https://github.com/user-attachments/files/1/h.zip",
                    "https://private-user-images.githubusercontent.com/1/a.png"):
            self.assertTrue(fh.sends_token(url), url)
        for url in ("https://example.com/a.png", "http://github.com/user-attachments/files/1/h.zip",
                    "https://github.com.evil.test/a.png", "https://evilgithubusercontent.com/a.png",
                    "file:///etc/passwd"):
            self.assertFalse(fh.sends_token(url), url)

    def run_download(self, url):
        calls = []

        def fake_run(cmd, **kw):
            calls.append((cmd, kw.get("input")))
            return mock.Mock(returncode=0, stdout="TOKEN123", stderr="")
        with mock.patch.object(fh.subprocess, "run", fake_run):
            ok = fh.download(url, "/dev/null")
        return ok, calls

    def test_an_outside_host_gets_no_token(self):
        ok, calls = self.run_download("https://example.com/mockup.png")
        self.assertTrue(ok)
        self.assertFalse(any(cmd[:3] == ["gh", "auth", "token"] for cmd, _ in calls))
        self.assertTrue(all("TOKEN123" not in (inp or "") for _, inp in calls))

    def test_a_github_attachment_gets_the_token(self):
        ok, calls = self.run_download("https://github.com/user-attachments/files/1/h.zip")
        self.assertTrue(ok)
        self.assertIn("TOKEN123", calls[-1][1])

    def test_non_https_is_refused(self):
        for url in ("file:///etc/passwd", "http://example.com/a.png"):
            ok, calls = self.run_download(url)
            self.assertFalse(ok)
            self.assertEqual(calls, [])


class GhGet(unittest.TestCase):
    def fake(self, stderr):
        return mock.Mock(returncode=1, stdout="", stderr=stderr)

    def test_only_an_http_404_reads_as_missing(self):
        with mock.patch.object(fh.subprocess, "run", return_value=self.fake("gh: Not Found (HTTP 404)")):
            self.assertIsNone(fh.gh_get("repos/x/y/issues/1/parent"))
        with mock.patch.object(fh.subprocess, "run",
                               return_value=self.fake("gh: Server Error: issue 404 Not Found upstream (HTTP 502)")):
            with self.assertRaises(fh.GitHubError):
                fh.gh_get("repos/x/y/issues/1/sub_issues")


class Unzip(unittest.TestCase):
    def test_keeps_folders_and_refuses_paths_outside(self):
        with tempfile.TemporaryDirectory() as tmp:
            zpath = os.path.join(tmp, "h.zip")
            with zipfile.ZipFile(zpath, "w") as z:
                z.writestr("Hours Table.dc.html", "<html></html>")
                z.writestr("images/icons/a.svg", "<svg/>")
                z.writestr("../escape.txt", "no")
                z.writestr("__MACOSX/._x", "no")
            out = os.path.join(tmp, "out")
            written = fh.unzip(zpath, out)
            self.assertEqual(sorted(written), ["Hours Table.dc.html", os.path.join("images", "icons", "a.svg")])
            self.assertFalse(os.path.exists(os.path.join(tmp, "escape.txt")))

    def test_skips_members_over_the_size_cap(self):
        with tempfile.TemporaryDirectory() as tmp:
            zpath = os.path.join(tmp, "h.zip")
            with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
                z.writestr("big.png", b"0" * 2048)
                z.writestr("small.png", b"0" * 10)
            out = os.path.join(tmp, "out")
            with mock.patch.object(fh, "MAX_MEMBER_BYTES", 1024):
                written = fh.unzip(zpath, out)
            self.assertEqual(written, ["small.png"])
            self.assertFalse(os.path.exists(os.path.join(out, "big.png")))

    def test_stops_at_the_total_cap(self):
        with tempfile.TemporaryDirectory() as tmp:
            zpath = os.path.join(tmp, "h.zip")
            with zipfile.ZipFile(zpath, "w") as z:
                z.writestr("a.png", b"0" * 600)
                z.writestr("b.png", b"0" * 600)
            with mock.patch.object(fh, "MAX_ZIP_BYTES", 1000):
                written = fh.unzip(zpath, os.path.join(tmp, "out"))
            self.assertEqual(written, ["a.png"])


if __name__ == "__main__":
    unittest.main()
