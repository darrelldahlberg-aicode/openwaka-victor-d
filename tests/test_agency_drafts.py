import json
import subprocess
import sys
from pathlib import Path
from unittest import TestCase

script = Path(__file__).resolve().parents[1] / 'skills/agency-draft-team/scripts/drafts.py'


def run(target, replies):
    data = [{"target": target, "request": "Synthetic planning brief"}, *replies]
    return subprocess.run([sys.executable, str(script)], text=True, capture_output=True,
                          input="".join(json.dumps(item) + "\n" for item in data))


class DraftTests(TestCase):
    def test_team_and_independent_roles(self):
        process = run("team", [f"draft {i}" for i in range(14)])
        self.assertEqual(process.returncode, 0, process.stderr)
        rows = list(map(json.loads, process.stdout.splitlines()))
        self.assertTrue(rows[-1]["human_review_required"])
        self.assertEqual(len(set(rows[-1]["complete"])), 14)
        self.assertEqual(rows[-2]["role"], "dot")
        self.assertEqual(rows[-4]["role"], "kimberly")
        self.assertEqual(len(rows[-2]["evidence"]), 13)
        for name in rows[-1]["complete"]:
            single = run(name, ["private"])
            self.assertEqual(single.returncode, 0)
            self.assertEqual(json.loads(single.stdout.splitlines()[0])["evidence"], [])
            self.assertEqual(json.loads(single.stdout.splitlines()[1])["complete"], [name])

    def test_reject_unknown_and_stop_on_missing_result(self):
        self.assertNotEqual(run("other", ["private"]).returncode, 0)
        failed = run("team", ["ok", ""])
        self.assertNotEqual(failed.returncode, 0)
        self.assertNotIn("human_review_required", failed.stdout)

    def test_publishing(self):
        result = run("publishing", ["copy", "hold", "pending", "review"])
        rows = list(map(json.loads, result.stdout.splitlines()))
        self.assertEqual(rows[-1]["complete"], ["adley", "kimberly", "paige", "dot"])
        self.assertTrue(rows[-1]["human_review_required"])
        self.assertEqual(rows[2]["evidence"], [["adley", "copy"], ["kimberly", "hold"]])
        self.assertNotEqual(run("publishing", ["copy", ""]).returncode, 0)
