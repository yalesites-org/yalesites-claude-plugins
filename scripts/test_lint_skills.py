#!/usr/bin/env python3
"""Tests for lint_skills.py: each rule has a passing and a failing skill."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import lint_skills  # noqa: E402

GOOD = "---\nname: demo\ndescription: Use when demoing.\n---\n# Demo\n"


class LintCase(unittest.TestCase):
    def make(self, body=GOOD, name="demo", extra_files=()):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        skill = Path(tmp.name) / "plug" / "skills" / name
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text(body)
        for rel in extra_files:
            (skill / rel).parent.mkdir(parents=True, exist_ok=True)
            (skill / rel).write_text("x")
        return Path(tmp.name)

    def findings(self, **kw):
        found, _ = lint_skills.lint_tree(self.make(**kw))
        return [(f.level, f.message) for f in found]

    def test_clean_skill_has_no_findings(self):
        self.assertEqual(self.findings(), [])

    def test_unparseable_yaml_is_an_error(self):
        body = "---\nname: demo\ndescription: Use when: colons break it\n---\n"
        self.assertEqual(self.findings(body=body)[0][0], "error")

    def test_missing_frontmatter_is_an_error(self):
        self.assertIn("missing frontmatter", self.findings(body="# no meta\n")[0][1])

    def test_missing_description_is_an_error(self):
        out = self.findings(body="---\nname: demo\n---\n")
        self.assertIn(("error", "frontmatter 'description' is missing or empty"), out)

    def test_bad_name_that_also_mismatches_still_errors(self):
        body = "---\nname: Demo_Skill\ndescription: d\n---\n"
        out = self.findings(body=body, name="demo")
        self.assertIn("error", [lvl for lvl, _ in out])

    def test_crlf_frontmatter_parses(self):
        self.assertEqual(self.findings(body=GOOD.replace("\n", "\r\n")), [])

    def test_dash_prefixed_line_does_not_close_frontmatter(self):
        body = "---\nname: demo\ndescription: |\n  one\n  ---x\n  two\n---\n"
        self.assertEqual(self.findings(body=body), [])

    def test_backticked_prose_path_is_not_checked(self):
        # Skills name other skills' files in prose; only links are verified.
        self.assertEqual(self.findings(body=GOOD + "See `references/other.md`.\n"), [])

    def test_similar_filename_does_not_hide_orphan(self):
        out = self.findings(
            body=GOOD + "See [d](references/data.md)\n",
            extra_files=["references/data.md", "references/a.md"],
        )
        self.assertEqual([m for _, m in out], ["references/a.md is never mentioned in SKILL.md"])

    def test_name_mismatch_is_only_a_warning(self):
        out = self.findings(name="other")
        self.assertEqual([lvl for lvl, _ in out], ["warning"])

    def test_bad_name_format_is_an_error(self):
        body = "---\nname: Demo_Skill\ndescription: d\n---\n"
        self.assertEqual(self.findings(body=body, name="Demo_Skill")[0][0], "error")

    def test_long_description_warns(self):
        body = "---\nname: demo\ndescription: " + "a" * 1600 + "\n---\n"
        self.assertEqual(self.findings(body=body)[0][0], "warning")

    def test_long_skill_warns(self):
        out = self.findings(body=GOOD + "line\n" * 600)
        self.assertEqual(out[0][0], "warning")

    def test_broken_markdown_link_is_an_error(self):
        out = self.findings(body=GOOD + "See [x](references/gone.md)\n")
        self.assertEqual(out, [("error", "references 'references/gone.md' but that file does not exist")])

    def test_existing_link_passes(self):
        body = GOOD + "See [x](references/here.md)\n"
        self.assertEqual(self.findings(body=body, extra_files=["references/here.md"]), [])

    def test_skill_dir_path_is_checked(self):
        out = self.findings(body=GOOD + "run `${CLAUDE_SKILL_DIR}/scripts/run.sh`\n")
        self.assertEqual(out[0][0], "error")

    def test_orphan_reference_warns(self):
        out = self.findings(extra_files=["references/unused.md"])
        self.assertEqual(out[0][0], "warning")

    def test_strict_fails_on_warning_only(self):
        root = self.make(name="other")
        self.assertEqual(lint_skills.main([str(root)]), 0)
        self.assertEqual(lint_skills.main([str(root), "--strict"]), 1)

    def test_empty_tree_fails(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(lint_skills.main([d]), 1)


if __name__ == "__main__":
    unittest.main()
