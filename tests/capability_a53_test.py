"""A5.3: verify 33 pinned app/CAP audit decisions without licensing product claims."""
import json
import unittest
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"12-CAPABILITY-E-IMPLEMENTAZIONI"
def load(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))

class A53PinnedDecisionGate(unittest.TestCase):
    def setUp(self):
        self.ledger=load("A53_DIRECT_SOURCE_DECISIONS_2026-12-11.json")
        self.before=load("A52_FEATURE_PROOF_GATES_2026-12-11.json")
        self.registry=load("REGISTRO_CAPABILITY.json")

    def test_exact_33_matches_prior_and_no_certification(self):
        a={(x["app"],x["id"],x["source_head_sha"],x["canonical_state"]) for x in self.ledger["records"]}
        b={(x["app"],x["cap_id"],x["source_sha"],x["prior_state"]) for x in self.before["rows"]}
        self.assertEqual(len(a),33)
        self.assertEqual(a,b)
        self.assertEqual(self.ledger["checks"]["cap_app_pairs"],33)
        self.assertEqual(self.ledger["checks"]["unique_caps"],32)
        self.assertEqual(self.ledger["checks"]["exact_pr_id_searches"],33)
        self.assertEqual(self.ledger["checks"]["exact_cap_pr_hits"],0)
        self.assertEqual(self.ledger["checks"]["capabilities_proven_end_to_end"],0)
        self.assertEqual(self.ledger["checks"]["canonical_promotions"],0)

    def test_source_pins_test_candidates_and_32_canonical_links(self):
        expected={}
        for x in self.ledger["records"]:
            self.assertEqual(x["source_head_sha"],self.ledger["pins"][x["app"]])
            self.assertIn(x["source_head_sha"],x["source_url"])
            self.assertIn(x["source_head_sha"],x["adjacent_test_url"])
            self.assertFalse(x["full_contract_code_proven"])
            self.assertFalse(x["feature_ui_route_proven"])
            self.assertFalse(x["feature_specific_test_proven"])
            self.assertFalse(x["cap_specific_pr_found_by_id"])
            self.assertFalse(x["device_verified"])
            self.assertEqual(x["decision"],"KEEP_PRIOR_STATUS_NOT_IMPLEMENTATION_CERTIFIED")
            expected[(x["app"],x["id"])]=(x["canonical_state"],x["source_path"])
        actual={}
        for rec in self.registry["records"]:
            decision=rec.get("a53_source_decision")
            if decision:
                self.assertIn("a51_proof_review",rec)
                self.assertIn("a52_proof_gate",rec)
                self.assertEqual(decision["effect"],"NONE_ON_CANONICAL_STATE_OR_RELEASE")
                for link in decision["by_app"]:
                    self.assertEqual(rec["app_states"][link["app"]],link["canonical_state"])
                    actual[(link["app"],rec["id"])]=(link["canonical_state"],link["source_path"])
        self.assertEqual(actual,expected)
        self.assertEqual(len(actual),33)

if __name__=="__main__":
    unittest.main()
