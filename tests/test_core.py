import unittest
from lab.core import run
class CoreTests(unittest.TestCase):
    def test_missing_not_pass(self):
        r=run({"candidate":{"id":"SIM-1","age_years":25,"fictional_marker":"alpha"}})
        self.assertEqual(r["status"],"needs_review_missing_evidence")
    def test_exclusion(self):
        r=run({"candidate":{"id":"SIM-1","age_years":25,"fictional_marker":"alpha","fictional_conflict":True}})
        self.assertEqual(r["status"],"simulated_mismatch")
    def test_fictional_match(self):
        r=run({"candidate":{"id":"SIM-1","age_years":25,"fictional_marker":"alpha","fictional_conflict":False}})
        self.assertEqual(r["status"],"simulated_match")
