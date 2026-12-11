"""Three-axis audit: evidence, owner decisions and scoped completion stay separate."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import reconcile_capability_evidence as reconcile


class CapabilityEvidenceTriageTests(unittest.TestCase):
    def setUp(self):
        self.inventory = {"schema_version": 1, "repositories": [
            {"name": "Example", "head_sha": "a" * 40,
             "access_status": "ACCESSIBLE_2026-12-11"}]}
        self.registry = {"schema_version": 1, "records": [
            {"id": "CAP-0001", "title": "Feature", "next_gate": "Review",
             "app_states": {"Example": "CI_VERIFIED", "Legacy": "PROPOSTA"},
             "integration_ease_percent": {"Example": 70, "Legacy": 30},
             "implementation_evidence": {"Example": {
                 "source_sha": "b" * 40, "source_path": "feature.dart",
                 "test_path": "test/feature_test.dart", "source_state": "MERGED",
                 "merged_pr": "https://github.com/x/y/pull/1",
                 "ci_check_url": "https://github.com/x/y/actions/runs/1"}},
             "partial_source_evidence_v28": {"Example": {
                 "full_capability_complete": False}},
            }]}
    def test_partial_and_historical_do_not_become_complete(self):
        r = reconcile.reconcile(self.registry, self.inventory)
        self.assertEqual(r["counts"]["associations"], 2)
        by_app = {x["app"]: x for x in r["associations"]}
        self.assertEqual(by_app["Example"]["completion"], "PARZIALE")
        self.assertTrue(by_app["Example"]["historical_structured_ci"])
        self.assertFalse(by_app["Example"]["structured_ci_on_observed_head"])
        self.assertIn("FUNCTIONAL_DELTA_REMAINS", by_app["Example"]["remaining_gates"])
        self.assertEqual(by_app["Legacy"]["product_decision"], "NOT_DOCUMENTED")
        self.assertEqual(by_app["Legacy"]["completion"], "DA_VERIFICARE")
        self.assertIn("APP_NAME_REPOSITORY_MAPPING_NOT_ESTABLISHED",
                      by_app["Legacy"]["remaining_gates"])
    def test_same_head_ci_without_scope_is_not_product_completion(self):
        self.registry["records"][0]["implementation_evidence"]["Example"]["source_sha"] = "a" * 40
        row = reconcile.reconcile(self.registry, self.inventory)["associations"][0]
        self.assertTrue(row["structured_ci_on_observed_head"])
        self.assertEqual(row["completion"], "PARZIALE")
        self.assertEqual(row["product_decision"], "NOT_DOCUMENTED")
    def test_owner_decision_and_scoped_completion_require_citation(self):
        row = self.registry["records"][0]
        row["app_product_decisions"] = {"Example": {"decision": "APPROVATA"}}
        with self.assertRaisesRegex(ValueError, "Product decision"):
            reconcile.reconcile(self.registry, self.inventory)
        row["app_product_decisions"]["Example"]["evidence_ref"] = "PRODUCT_BIBLE@SHA"
        row["app_scope_completion"] = {"Example": {
            "state": "COMPLETA_PER_SCOPE", "scope": "exact MVP only",
            "evidence_ref": "https://github.com/x/y/actions/runs/1"}}
        out = reconcile.reconcile(self.registry, self.inventory)
        self.assertEqual(out["associations"][0]["completion"], "COMPLETA_PER_SCOPE")
        self.assertEqual(out["associations"][0]["product_decision"], "APPROVATA")
    def test_orphan_or_duplicate_fails(self):
        self.registry["records"][0]["app_scope_completion"] = {"Other": {
            "state": "DA_VERIFICARE", "scope": "x", "evidence_ref": "source"}}
        with self.assertRaisesRegex(ValueError, "Orphan"):
            reconcile.reconcile(self.registry, self.inventory)
        self.registry["records"][0].pop("app_scope_completion")
        self.registry["records"].append(copy.deepcopy(self.registry["records"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            reconcile.reconcile(self.registry, self.inventory)
    def test_partial_scope_admissions_have_pinned_evidence_and_no_completion(self):
        base = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"
        reg = json.loads((base / "REGISTRO_CAPABILITY.json").read_text())
        scoped = [(c["id"], app, d) for c in reg["records"]
                  for app, d in c.get("app_scope_completion", {}).items()]
        self.assertEqual(len(scoped), 12)
        for cid, app, record in scoped:
            with self.subTest(cap_id=cid, app=app):
                self.assertEqual(record["state"], "PARZIALE")
                self.assertEqual(len(record["evidence_source_sha"]), 40)
                self.assertIn(record["evidence_source_sha"], record["evidence_ref"])
                self.assertFalse(record["contract_completion_confirmed"])
                self.assertFalse(record["current_head_device_pass"])
                self.assertTrue(record["remaining_gate"])

    def test_live_canonical_associations_are_not_lost(self):
        base = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"
        reg = json.loads((base / "REGISTRO_CAPABILITY.json").read_text())
        inv = json.loads((base / "SOURCE_INVENTORY.json").read_text())
        out = reconcile.reconcile(reg, inv)
        self.assertEqual(out["counts"]["caps"], len(reg["records"]))
        self.assertEqual(out["counts"]["associations"],
                         sum(len(r["app_states"]) for r in reg["records"]))
        self.assertEqual(out["counts"]["apps"],
                         len({app for r in reg["records"] for app in r["app_states"]}))
        self.assertEqual(out["counts"]["explicit_product_decisions"], 0)
        scope = next(row for row in out["associations"]
                     if row["cap_id"] == "CAP-0102" and row["app"] == "Agenda-per-Anna")
        self.assertEqual(scope["completion"], "PARZIALE")
        self.assertIn("FUNCTIONAL_DELTA_REMAINS", scope["remaining_gates"])
        missing = next(row for row in out["associations"]
                       if row["cap_id"] == "CAP-0014" and row["app"] == "Agenda-per-Anna")
        self.assertIn("CI_WITHOUT_STRUCTURED_IMPLEMENTATION_EVIDENCE",
                      missing["remaining_gates"])


if __name__ == "__main__":
    unittest.main()
