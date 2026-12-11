"""A5.1: all 33 unresolved source reviews are accounted for without false admissions."""
import json
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "12-CAPABILITY-E-IMPLEMENTAZIONI"

def load(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))

class A51EvidenceGate(unittest.TestCase):
    def setUp(self):
        self.ledger = load("A51_DIRECT_PROOF_REVIEW_2026-12-11.json")
        self.catalog = load("REGISTRO_CAPABILITY.json")
        self.anna = load("A43_ANNA_REMAINING_2026-12-11.json")
        self.notes = load("A43_NOTES_REMAINING_2026-12-11.json")

    def test_exact_33_missing_pairs_and_source_pin(self):
        expected = {(r["app"], r["id"], r["source_head_sha"], r["state"])
                    for x in (self.anna, self.notes) for r in x["records"]
                    if r["grade"] == "NO_DIRECT_EVIDENCE"}
        actual = {(r["app"], r["cap_id"], r["source_sha"], r["canonical_state"])
                  for r in self.ledger["reviews"]}
        self.assertEqual(len(expected), 33)
        self.assertEqual(len(actual), 33)
        self.assertEqual(actual, expected)
        self.assertEqual(self.ledger["reviewed_pairs"], 33)
        self.assertEqual(self.ledger["distinct_capabilities"], 32)

    def test_canonical_app_states_unchanged_and_reviews_linked(self):
        found = {}
        for record in self.catalog["records"]:
            review = record.get("a51_proof_review")
            if review:
                for app, evidence in review["by_app"].items():
                    self.assertEqual(record["app_states"][app], evidence["retains_state"])
                    self.assertEqual(evidence["grade"], "NOT_VERIFIED_AFTER_TARGETED_SEARCH")
                    self.assertEqual(evidence["evidence_file"], "A51_DIRECT_PROOF_REVIEW_2026-12-11.json")
                    found[(app, record["id"])] = evidence["source_sha"]
        self.assertEqual(found, {(r["app"],r["cap_id"]):r["source_sha"]
                                for r in self.ledger["reviews"]})

    def test_no_false_feature_absence_ci_device_or_pr_claims(self):
        for r in self.ledger["reviews"]:
            self.assertEqual(r["audit_status"], "NOT_VERIFIED_AFTER_TARGETED_SEARCH")
            self.assertIsNone(r["code"]["positive_source_path"])
            self.assertFalse(r["code"]["scope_proven"])
            self.assertIsNone(r["ui"]["verified_route"])
            self.assertFalse(r["ui"]["production_flag_verified"])
            self.assertFalse(r["test"]["executed_for_feature"])
            self.assertIsNone(r["test"]["specific_test_path"])
            self.assertFalse(r["pr"]["case_specific_diff_verified"])
            self.assertIsNotNone(r["test"]["general_flutter_ci"])

if __name__ == "__main__":
    unittest.main()
