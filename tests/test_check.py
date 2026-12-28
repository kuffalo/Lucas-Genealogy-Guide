"""Tests for starter/check.py and starter/blind.py. Run from the main folder: python3 -m unittest discover tests

Each test copies the invented example family, plants one mistake and expects the checker to name it.
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.dir = Path(self.temp.name) / "family"
        shutil.copytree(ROOT / "example", self.dir)

    def tearDown(self):
        self.temp.cleanup()

    def run_check(self, folder=None, *options):
        run = subprocess.run([sys.executable, str(ROOT / "starter/check.py"), str(folder or self.dir), *options],
                             capture_output=True, text=True)
        self.assertEqual(run.stderr, "")
        return run.returncode, run.stdout

    def change(self, file, old, new):
        path = self.dir / file
        text = path.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, f"{old!r} should be in {file} once")
        path.write_text(text.replace(old, new), encoding="utf-8")

    def expect(self, message, code=1):
        got, out = self.run_check()
        self.assertIn(message, out)
        self.assertEqual(got, code)

    def test_clean(self):
        for folder in (ROOT / "example", ROOT / "starter"):
            code, out = self.run_check(folder)
            self.assertEqual(code, 0, out)
            self.assertIn("0 errors, 0 to look at", out)

    def test_likely_without_source(self):
        self.change("tree.md", "right Peter | S5 |", "right Peter |  |")
        self.expect("Likely, but no source number")

    def test_index_result_wording(self):
        self.change("search-log.md", "Nothing. Test: found Rosa", "No results. Test: found Rosa")
        self.expect("must start with 'Found' or 'Nothing'")

    def test_index_blank_test(self):
        self.change("search-log.md", "Test: found Rosa Testman, 1860, searched the same way", "Test:")
        self.expect("empty index search")

    def test_doubt_number(self):
        self.change("doubts.md", "| 24 |", "| 24 (S6) |")
        self.expect("must hold only ancestor numbers")

    def test_stacked_guess(self):
        self.change("hypotheses.md", "| 48 |", "| 96 | Someone |  |  |  | Hypothesis: a record |  |\n| 48 |")
        self.expect("rests on another guess, no. 48", code=0)

    def test_living_details(self):
        self.change("tree.md", "| 2 | Living |  |", "| 2 | Living | 1950 |")
        self.expect("a living person's row holds only")

    def test_may_be_living(self):
        self.change("tree.md", "| 2 | Living |  |  |  | Living |  |", "| 2 | Joan Muster | 1950 |  |  | Confirmed | S6 |")
        self.expect("may be living")

    def test_living_file_not_ignored(self):
        (self.dir / "living.md").write_text("invented", encoding="utf-8")
        self.expect("Git would keep it")
        (self.dir / ".gitignore").write_text("living.md\nprivate/\n", encoding="utf-8")
        self.assertEqual(self.run_check()[0], 0)

    def test_no_blind_reading(self):
        self.change("sources.md", "/b/41 | Original | Blind |", "/b/41 | Original | Yes |")
        self.expect("no record behind it has had a blind second reading", code=0)

    def test_family_needs_told(self):
        self.change("tree.md", "| Confirmed | S1 |", "| Confirmed (family) | S1 |")
        self.expect("no source of the kind Told")
        self.change("sources.md", "/b/41 | Original | Blind |", "/b/41 | Told | Yes |")
        self.assertNotIn("no source of the kind Told", self.run_check()[1])

    def test_weak(self):
        _, out = self.run_check(None, "--weak")
        self.assertIn("no. 24 Jakob Sample, weaver: 1 rest on it. Tried to break it: Partly", out)

    def test_claims(self):
        def git(*args):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                            "-c", "commit.gpgsign=false", *args], cwd=self.dir, check=True, capture_output=True)
        git("init")
        git("add", "-A")
        git("commit", "-m", "start")
        self.assertNotIn("CLAIM", self.run_check(None, "--claims")[1])
        self.change("tree.md", "Likely: Peter's own marriage or baptism, to show that this is the right Peter", "Confirmed")
        self.change("tree.md", "| 13 | Rosa Testman |", "| 13 | Rosa Festman |")
        self.change("namesakes.md", "| 12 | Peter Sample, son of Karl |", "| 12 | Peter Sample, miller |")
        _, out = self.run_check(None, "--claims")
        for claim in ("raised to Confirmed: no. 24", "renamed: no. 13", "ruled out: Peter Sample, miller"):
            self.assertIn(claim, out)

    def test_blind_copies(self):
        project, out = self.dir.parent / "project", self.dir.parent / "batch"
        shutil.copytree(ROOT / "starter", project)
        image = project / "evidence" / "1889_sample-mateo_baptism_exampleton.jpg"
        image.write_bytes(b"image")
        run = lambda folder: subprocess.run([sys.executable, str(project / "blind.py"), str(folder), str(image)],
                                            capture_output=True, text=True)
        self.assertNotEqual(run(project / "inside").returncode, 0)
        self.assertEqual(run(out).returncode, 0)
        self.assertEqual(sorted(p.name for p in out.iterdir()), ["01.jpg", "BLIND-READING.md"])
        self.assertIn("sample-mateo", (project / "blind-key.md").read_text(encoding="utf-8"))
        self.assertNotEqual(run(out).returncode, 0)


if __name__ == "__main__":
    unittest.main()
