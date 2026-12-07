#!/usr/bin/env python3
"""Tests for tools/check_content.py using temporary directories."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

# Add tools directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
import check_content


class TestSlugify(unittest.TestCase):
    def test_slugify_basic(self):
        self.assertEqual(check_content._slugify("Purpose and Learning Outcomes"), "purpose-and-learning-outcomes")

    def test_slugify_punctuation(self):
        self.assertEqual(check_content._slugify("VaR (95%) - How bad?"), "var-95-how-bad")

    def test_slugify_spaces(self):
        self.assertEqual(check_content._slugify("  Multiple   Spaces  "), "multiple-spaces")


class TestHeadings(unittest.TestCase):
    def test_headings_extraction(self):
        text = "# Main Heading\n## Sub heading\n### Sub-sub\nNot a heading\n# Another One"
        headings = check_content._headings(text)
        self.assertEqual(len(headings), 4)
        self.assertEqual(headings[0], (1, "Main Heading", "main-heading"))
        self.assertEqual(headings[1], (2, "Sub heading", "sub-heading"))


class TestCheckModules(unittest.TestCase):
    def test_all_sections_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            core = root / "01-core" / "01-test"
            core.mkdir(parents=True)
            readme = core / "README.md"
            readme.write_text("# Purpose and Learning Outcomes\n\n# Prerequisites and Estimated Hours\n\n# Core Free Video Course\n\n# Original Notes\n\n# Practice\n\n# Move on when you can\n\n# Mini-project\n")
            errors = []
            check_content.check_modules(root, errors)
            self.assertEqual(errors, [])

    def test_missing_section(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            core = root / "01-core" / "01-test"
            core.mkdir(parents=True)
            readme = core / "README.md"
            readme.write_text("# Purpose and Learning Outcomes\n\n# Original Notes\n")
            errors = []
            check_content.check_modules(root, errors)
            self.assertTrue(any("missing section heading" in e for e in errors))


class TestResourceMetadata(unittest.TestCase):
    def test_resource_with_access_and_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            md = root / "test.md"
            md.write_text("- **Video:** Test https://ocw.mit.edu/courses/x/\n  - URL: https://ocw.mit.edu/courses/x/\n  - access: A\n  - last_verified: 2026-12-07\n")
            errors = []
            check_content.check_resource_metadata(root, errors)
            self.assertEqual(errors, [])

    def test_resource_missing_access(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            md = root / "test.md"
            md.write_text("- **Video:** Test https://ocw.mit.edu/courses/x/\n  - URL: https://ocw.mit.edu/courses/x/\n  - last_verified: 2026-12-07\n")
            errors = []
            check_content.check_resource_metadata(root, errors)
            self.assertTrue(any("lacks 'access: A|B'" in e for e in errors))

    def test_resource_missing_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            md = root / "test.md"
            md.write_text("- **Video:** Test https://ocw.mit.edu/courses/x/\n  - URL: https://ocw.mit.edu/courses/x/\n  - access: A\n")
            errors = []
            check_content.check_resource_metadata(root, errors)
            self.assertTrue(any("last_verified" in e and "lacks" in e for e in errors))

    def test_placeholder_excluded(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            md = root / "test.md"
            md.write_text("- **Course:** Example https://example.com/course\n  - access: A\n  - last_verified: 2026-12-07\n")
            errors = []
            check_content.check_resource_metadata(root, errors)
            self.assertEqual(errors, [])


class TestInternalLinks(unittest.TestCase):
    def test_valid_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("See [b](./b.md).")
            (root / "b.md").write_text("# B\n")
            errors = []
            check_content.check_internal_links(root, errors)
            self.assertEqual(errors, [])

    def test_broken_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("See [c](./c.md).")
            errors = []
            check_content.check_internal_links(root, errors)
            self.assertTrue(any("broken internal link" in e for e in errors))

    def test_valid_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("# Section One\n\nSee [](#section-one).\n")
            errors = []
            check_content.check_internal_links(root, errors)
            self.assertEqual(errors, [])

    def test_broken_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("# Section One\n\nSee [](#nonexistent).\n")
            errors = []
            check_content.check_internal_links(root, errors)
            self.assertTrue(any("broken anchor" in e for e in errors))

    def test_cross_file_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("See [b](b.md#section-two).")
            (root / "b.md").write_text("# Section Two\n")
            errors = []
            check_content.check_internal_links(root, errors)
            self.assertEqual(errors, [])

    def test_cross_file_broken_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("See [b](b.md#nope).")
            (root / "b.md").write_text("# Section Two\n")
            errors = []
            check_content.check_internal_links(root, errors)
            self.assertTrue(any("broken anchor" in e for e in errors))


class TestStructure(unittest.TestCase):
    def test_expected_core_module_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            errors = []
            check_content.check_structure(root, errors)
            self.assertTrue(any("expected core module file missing" in e for e in errors))

    def test_expected_track_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            errors = []
            check_content.check_structure(root, errors)
            self.assertTrue(any("expected track directory missing" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
