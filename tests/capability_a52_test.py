"""A5.2: 33 immutable-source feature proof gates without false admissions."""
import json
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "12-CAPABILITY-E-IMPLEMENTAZIONI"

def load(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))

class A52ProofGates(unittest.TestCase):
    def setUp(self):
        self.ledger = load("A52_FEATURE_PROOF_GATES_2026-12-11.json")
        self.before = load("A51_DIRECT_PROOF_REVIEW_2026-12-11.json")
        self.catalog = load("REGISTRO_CAPABILITY.json")

    def test_exact_33_coverage_and_no_feature_proof_invented(self):
        prior = {(x["app"],x["cap_id"],x["source_sha"],x["canonical_state"]) for x in self.before["reviews"]}
        current = {(x["app"],x["cap_id"],x["source_sha"],x["prior_state"]) for x in self.ledger["rows"]}
        self.assertEqual(len(current),33)
        self.assertEqual(prior,current)
        self.assertEqual(self.ledger["counts"]["positive_full_capability_proofs"],0)
        self.assertEqual(self.ledger["counts"]["promotions"],0)
        for x in self.ledger["rows"]:
            self.assertEqual(x["outcome"],"DIRECT_FEATURE_PROOF_STILL_OPEN")
            self.assertFalse(x["code"]["feature_source_verified"])
            self.assertFalse(x["ui"]["route_verified"])
            self.assertFalse(x["ui"]["feature_flag_verified"])
            self.assertFalse(x["test"]["specific_test_verified"])
            self.assertFalse(x["test"]["device_verified"])
            self.assertFalse(x["pr"]["feature_diff_verified"])
            if x["code"]["read_pinned_source"]:
                self.assertIn(x["source_sha"],x["code"]["read_pinned_source"])

    def test_all_32_canonical_caps_reconciled_without_status_promotion(self):
        expected = {(x["app"],x["cap_id"]):x["prior_state"] for x in self.ledger["rows"]}
        actual = {}
        for rec in self.catalog["records"]:
            a52 = rec.get("a52_proof_gate")
            if a52:
                self.assertEqual(a52["ledger"],"A52_FEATURE_PROOF_GATES_2026-12-11.json")
                self.assertIn("a51_proof_review",rec)
                for x in a52["app_pairs"]:
                    self.assertEqual(x["proof"],"DIRECT_FEATURE_PROOF_STILL_OPEN")
                    self.assertEqual(x["state_kept"],rec["app_states"][x["app"]])
                    actual[(x["app"],rec["id"])] = x["state_kept"]
        self.assertEqual(actual,expected)
        self.assertEqual(len(actual),33)

if __name__=="__main__":
    unittest.main()
