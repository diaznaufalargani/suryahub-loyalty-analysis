import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class QueryTests(unittest.TestCase):
    def test_sample_gap(self):
        out = subprocess.run([sys.executable, ROOT / "run.py"], capture_output=True, text=True, check=True).stdout
        rows = {line.split(",")[0]: line.split(",") for line in out.splitlines() if line}
        self.assertEqual(rows["all_records"][-1], "-30.0")
        self.assertEqual(rows["exclude_repeated_ids"][-1], "-10.0")

    def test_channel_shares_add_up(self):
        out = subprocess.run([sys.executable, ROOT / "run.py"], capture_output=True, text=True, check=True).stdout
        shares = [float(line.split(",")[-1]) for line in out.split("share_pct\n")[1].splitlines() if line]
        self.assertAlmostEqual(sum(shares), 100, places=1)


if __name__ == "__main__":
    unittest.main()
