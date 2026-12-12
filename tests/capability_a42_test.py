"""A4.2 scoped source/CI evidence must never auto-admit unreviewed features."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import a42_scope_audit as scope

BASE = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"


def canonical():
    def read(name):
        return json.loads((BASE / name).read_text(encoding="utf-8"))
    return (read("REGISTRO_CAPABILITY.json"), read("SOURCE_INVENTORY.json"),
            read("A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json"),
            read("A42_PROPOSAL_SOURCE_EVIDENCE_2026-12-11.json"))


class A42ScopeAuditTest(unittest.TestCase):
    def setUp(self):
        self.catalogue, self.inventory, self.a4, self.wave = canonical()

    def audit(self):
        return scope.reconcile(self.catalogue, self.inventory, self.a4, self.wave)

    def test_wave_preserves_199_caps_207_associations_and_predecessor(self):
        report = self.audit()
        c = report["counts"]
        self.assertEqual(c["registered_capabilities"], 199)
        self.assertEqual(c["all_catalogue_associations_three_apps"], 207)
        self.assertEqual(c["previously_scoped_A4"], 24)
        self.assertEqual(c["new_proposals_triaged_A42"], 51)
        self.assertEqual(c["new_real_scoped_or_partial_subfeatures"], 32)
        self.assertEqual(c["new_adjacent_not_equivalent"], 19)
        self.assertEqual(c["not_audited_yet"], 132)
        self.assertEqual(c["proposal_states_changed"], 0)
        self.assertEqual(len(report["rows"]), 207)
        self.assertEqual(c["device_or_play_pass_claimed"], 0)

    def test_new_note_qa_receipt_is_not_app_source_head(self):
        proof = self.wave["notes_ci"]
        self.assertNotEqual(proof["qa_workflow_head_sha"], proof["source_sha"])
        proof["steps"] = ["flutter_test_full_suite_no_pub SUCCESS"]
        with self.assertRaisesRegex(ValueError, "Notes Flutter proof"):
            self.audit()

    def test_adjacency_never_becomes_implemented(self):
        report = self.audit()
        row = next(r for r in report["rows"] if r["app"] == "Notes-Ecosistema"
                   and r["cap_id"] == "CAP-0149")
        self.assertEqual(row["source_scope"], "ADJACENT_NOT_EQUIVALENT")
        self.assertEqual(row["safe_action"], "DO_NOT_CLAIM_CAP_IMPLEMENTED")
        self.assertEqual(row["canonical_evidence_state_unchanged"], "PROPOSTA")

    def test_incomplete_qa_does_not_promote_proposals(self):
        proof = self.wave["notes_ci"]
        proof["conclusion"] = "FAILURE"
        with self.assertRaisesRegex(ValueError, "Notes Flutter proof"):
            self.audit()

    def test_modified_head_is_stale_even_if_ci_once_was_green(self):
        row = next(r for r in self.inventory["repositories"] if r["name"] == "Notes-Ecosistema")
        row["head_sha"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "Source HEAD/CI mismatch"):
            self.audit()

    def test_duplicate_a4_scope_fails_closed(self):
        row = self.wave["findings"][0]
        row["cap_id"] = "CAP-0093"
        row["registry_state"] = "SOURCE_REPORTED"
        with self.assertRaisesRegex(ValueError, "historical PROPOSTA"):
            self.audit()

    def test_no_outside_app_or_unknown_cap(self):
        self.wave["findings"][0]["repository"] = "riccardopinato/Another-App"
        with self.assertRaisesRegex(ValueError, "case identity"):
            self.audit()

    def test_all_new_records_include_source_test_paths_and_delta(self):
        self.wave["findings"][0]["test_paths"] = []
        with self.assertRaisesRegex(ValueError, "file evidence"):
            self.audit()

    def test_anna_cap0063_is_not_a_full_focus_engine(self):
        report = self.audit()
        row = next(r for r in report["rows"] if r["app"] == "Agenda-per-Anna"
                   and r["cap_id"] == "CAP-0063")
        self.assertEqual(row["source_scope"], "ADJACENT_NOT_EQUIVALENT")
        self.assertEqual(row["safe_action"], "DO_NOT_CLAIM_CAP_IMPLEMENTED")

    def test_previous_a4_scoped_automation_preserved(self):
        report = self.audit()
        row = next(r for r in report["rows"] if r["app"] == "Notes-Ecosistema"
                   and r["cap_id"] == "CAP-0185")
        self.assertEqual(row["audited_in"], "A4")
        self.assertEqual(row["canonical_evidence_state_unchanged"], "PROPOSTA")


if __name__ == "__main__":
    unittest.main()
