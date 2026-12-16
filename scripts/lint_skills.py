#!/usr/bin/env python3
"""Static lint for every SKILL.md under plugins/. No model calls, no network.

Errors fail the run. Warnings are advice and only fail with --strict.

Errors:   unparseable frontmatter, missing name/description, bad name format,
          SKILL.md links or ${CLAUDE_SKILL_DIR} paths that
          point at a file that does not exist.
Warnings: name != directory, description over 1536 chars, SKILL.md over 500 lines, references/ files SKILL.md never mentions.
"""
import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

MAX_DESCRIPTION = 1536  # Claude Code truncates the skill listing past this
MAX_LINES = 500
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Markdown links that start with a skill subdirectory. Backticked paths are
# deliberately not checked: skills often name other skills' or the project's
# files in prose, which made that check ~24 false positives.
LINK_RE = re.compile(r"\]\(((?:\./)?(?:references|scripts|assets)/[^)#\s]+)")
SKILL_DIR_RE = re.compile(r"\$\{CLAUDE_SKILL_DIR\}/([\w./-]+)")


@dataclass
class Finding:
    skill: str
    level: str  # "error" | "warning"
    message: str

    def __str__(self):
        return f"{self.level.upper():7} {self.skill}: {self.message}"


def read_frontmatter(text):
    """Return (mapping, error). Frontmatter is the block between the first two '---' lines."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None, "missing frontmatter (file must start with '---')"
    closing = re.search(r"^---[ \t]*$", text[4:], re.MULTILINE)
    if closing is None:
        return None, "frontmatter is never closed"
    try:
        data = yaml.safe_load(text[4 : 4 + closing.start()])
    except yaml.YAMLError as exc:
        return None, f"frontmatter is not valid YAML: {str(exc).splitlines()[0]}"
    if not isinstance(data, dict):
        return None, "frontmatter is not a key/value mapping"
    return data, None


class SkillLinter:
    def __init__(self, skill_dir: Path, label: str):
        self.dir = skill_dir
        self.label = label
        self.findings = []
        self.text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")

    def _add(self, level, message):
        self.findings.append(Finding(self.label, level, message))

    def run(self):
        meta, error = read_frontmatter(self.text)
        if error:
            self._add("error", error)
            return self.findings
        self._check_name(meta.get("name"))
        self._check_description(meta.get("description"))
        self._check_size()
        self._check_paths()
        self._check_orphans()
        return self.findings

    def _check_name(self, name):
        if not isinstance(name, str) or not name:
            self._add("error", "frontmatter 'name' is missing")
        else:
            if not NAME_RE.match(name):
                self._add("error", f"name '{name}' must be lowercase kebab-case")
            if name != self.dir.name:
                self._add("warning", f"name '{name}' differs from directory '{self.dir.name}' (fine if intentional; the name is what users invoke)")

    def _check_description(self, desc):
        if not isinstance(desc, str) or not desc.strip():
            self._add("error", "frontmatter 'description' is missing or empty")
        elif len(desc) > MAX_DESCRIPTION:
            self._add("warning", f"description is {len(desc)} chars (>{MAX_DESCRIPTION}); the listing truncates it")

    def _check_size(self):
        lines = self.text.count("\n") + 1
        if lines > MAX_LINES:
            self._add("warning", f"SKILL.md is {lines} lines (>{MAX_LINES}); move detail into references/")

    def _referenced_paths(self):
        return (
            set(LINK_RE.findall(self.text))
            | {p.rstrip(".,)") for p in SKILL_DIR_RE.findall(self.text)}
        )

    def _check_paths(self):
        for rel in sorted(self._referenced_paths()):
            if not (self.dir / rel).exists():
                self._add("error", f"references '{rel}' but that file does not exist")

    def _check_orphans(self):
        refs = self.dir / "references"
        if not refs.is_dir():
            return
        mentioned = {Path(p).as_posix().removeprefix("./") for p in self._referenced_paths()}
        words = set(re.findall(r"[\w./-]+", self.text))
        for f in sorted(refs.rglob("*")):
            rel = f.relative_to(self.dir).as_posix()
            if f.is_file() and rel not in mentioned and f.name not in words and rel not in words:
                self._add("warning", f"{rel} is never mentioned in SKILL.md")


def lint_tree(root: Path):
    findings, count = [], 0
    for skill_md in sorted(root.glob("*/skills/*/SKILL.md")):
        skill_dir = skill_md.parent
        label = f"{skill_dir.parent.parent.name}/{skill_dir.name}"
        findings += SkillLinter(skill_dir, label).run()
        count += 1
    return findings, count


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", default="plugins")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    args = parser.parse_args(argv)

    findings, count = lint_tree(Path(args.root))
    if count == 0:
        print(f"No SKILL.md files found under {args.root}/")
        return 1
    for f in findings:
        print(f)
    errors = sum(f.level == "error" for f in findings)
    warnings = len(findings) - errors
    print(f"\nLinted {count} skills: {errors} error(s), {warnings} warning(s).")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
