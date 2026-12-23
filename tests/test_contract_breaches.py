"""Run from the top folder: python3 -m unittest discover tests"""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContractBreaches(unittest.TestCase):
    def test_lists_the_five_high_risk_breaches_with_their_clauses(self):
        run = subprocess.run([sys.executable, ROOT / "scripts/run_sql.py", ROOT / "scripts/chapter-6/contract_breaches.sql"],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("-> 5 rows", run.stdout)
        found = [line for line in run.stdout.splitlines() if line.strip().startswith("V0")]
        self.assertEqual([line.split()[1] for line in found], ["I00639", "I00271", "I09182", "I08580", "I00530"])
        self.assertIn("urgent freight", found[1])


if __name__ == "__main__":
    unittest.main()
