"""Run: python -m unittest discover tests"""
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/scheduled-tasks/scripts/in_window.py"


class InWindow(unittest.TestCase):
    def check(self, code, *args):
        out = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, code, out.stdout + out.stderr)
        return out.stdout

    def test_window_edges(self):
        base = ("--days", "mon,thu", "--after", "14:30", "--before", "15:45", "--now")
        self.assertEqual(self.check(0, *base, "2026-01-05T14:30").strip(), "run")  # Monday
        self.check(0, *base, "2026-01-08T15:44")  # Thursday
        self.assertIn("too late", self.check(3, *base, "2026-01-05T15:45"))
        self.assertIn("earlier day", self.check(3, *base, "2026-01-05T09:00"))
        self.assertIn("not a run day", self.check(3, *base, "2026-01-06T15:00"))

    def test_no_limits_always_runs(self):
        self.check(0)

    def test_bad_input(self):
        self.check(2, "--days", "noday")
        self.check(2, "--before", "25:00")
        self.check(2, "--after", "15:00", "--before", "14:00")
        self.check(2, "--tz", "No/Such")


if __name__ == "__main__":
    unittest.main()
