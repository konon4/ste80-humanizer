"""Regression tests from the review of 4ffb67a (ste_check --avoid). Each one failed before the fix."""
import contextlib, io, os, sys, tempfile, unittest, subprocess
from pathlib import Path
REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import ste_check as s

def hits(text, avoid_txt):
    return [f.message for f in s.check(text, False, select={"avoid"}, avoid=s.load_avoid(avoid_txt))]

class AvoidWhitespace(unittest.TestCase):          # P2
    def test_nbsp_after_preposition(self):
        self.assertTrue(hits("Работа в рамках проекта.\n", "в рамках\n"))
    def test_phrase_across_hard_wrap(self):
        self.assertTrue(hits("Работа в\nрамках проекта.\n", "в рамках\n"))
    def test_double_space_in_list(self):
        self.assertTrue(hits("Работа в рамках проекта.\n", "в  рамках\n"))

class AvoidParsing(unittest.TestCase):             # P3
    def test_bom_first_entry(self):
        self.assertTrue(hits("В рамках проекта.\n", "﻿в рамках\n"))
    def test_bullets_as_in_profile_glossary(self):
        self.assertTrue(hits("В рамках проекта.\n", "- в рамках\n"))
    def test_hash_inside_phrase(self):
        self.assertEqual(hits("Variable c is set.\n", "C#\n"), [])
    def test_duplicate_keeps_hint(self):
        self.assertEqual(hits("В рамках.\n", "в рамках -> в\nВ рамках\n"), ["avoid 'в рамках' -> в"])
    def test_yo_equals_e(self):
        self.assertTrue(hits("Это все еще работает.\n", "всё ещё\n"))
    def test_inline_code_placeholder_not_matched(self):
        self.assertEqual(hits("Run `ls` now.\n", "code\n"), [])

class AvoidCli(unittest.TestCase):                 # P3
    def _main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try: return s.main(argv)
            except SystemExit as e: return e.code
    def test_select_avoid_without_list_is_usage_error(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "t.md"); p.write_text("В рамках.\n", encoding="utf-8")
            self.assertEqual(self._main(["--select", "avoid", str(p)]), 2)
    def test_avoid_with_compare_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, "t.md"); p.write_text("x\n", encoding="utf-8")
            self.assertEqual(self._main(["--compare", str(p), str(p), "--avoid", "/nonexistent"]), 2)
    def test_shipped_example_does_not_double_count(self):
        n = len(s.check("We leverage the cache.\n", False, avoid=s.load_avoid((REPO/"avoid.example.txt").read_text(encoding="utf-8"))))
        self.assertEqual(n, 1)

class TestFileLayout(unittest.TestCase):           # P3
    def test_direct_run_includes_avoid_tests(self):
        sys.path.insert(0, str(REPO / "tests"))
        import test_ste_check
        n = unittest.defaultTestLoader.loadTestsFromModule(test_ste_check).countTestCases()
        r = subprocess.run([sys.executable, str(REPO/"tests/test_ste_check.py")], capture_output=True, text=True, cwd=REPO)
        self.assertIn(f"Ran {n} tests", r.stderr)

if __name__ == "__main__":
    unittest.main()
