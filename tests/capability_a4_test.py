"""A4 evidence admission checks: no invented current CI or complete feature claims."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import a4_scoped_audit as a4

BASE = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"


def live():
    return (
        json.loads((BASE / "REGISTRO_CAPABILITY.json").read_text(encoding="utf-8")),
        json.loads((BASE / "SOURCE_INVENTORY.json").read_text(encoding="utf-8")),
        json.loads((BASE / "A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json").read_text(encoding="utf-8")),
    )


class A4SourceAuditTests(unittest.TestCase):
    def setUp(self):
        self.reg, self.inv, self.data = live()

    def test_scoped_live_audit_covers_every_canonical_association_without_promotion(self):
        outcome = a4.analyze(self.reg, self.inv, self.data)
        self.assertEqual(outcome["audited_repos"], 5)
        self.assertEqual(outcome["audited_scopes"], 35)
        self.assertEqual(outcome["source_test_scopes"], 32)
        self.assertEqual(outcome["pr_only_or_unverified"], 3)
        self.assertEqual(outcome["mapped_catalogue_associations"], 207)
        self.assertEqual(len(outcome["association_rows"]), 207)
        self.assertEqual(outcome["a4_reviewed_catalogue_associations"], 24)
        self.assertEqual(outcome["catalogue_associations_pending_a4"], 183)
        self.assertEqual(len(outcome["unmapped_crosswalks"]), 2)

    def test_no_notes_ci_evidence_invented_from_store_preflight(self):
        notes = next(x for x in self.data["apps"] if x["repository"].endswith("/Notes-Ecosistema"))
        self.assertIsNone(notes["ci_run_url"])
        notes["ci_run_url"] = "https://github.com/riccardopinato/Notes-Ecosistema/actions/runs/48571735827"
        with self.assertRaisesRegex(ValueError, "Contradictory"):
            a4.analyze(self.reg, self.inv, self.data)

    def test_stale_source_head_rejected_without_automatic_refresh(self):
        app = next(r for r in self.inv["repositories"] if r["name"] == "GalleryDrift")
        app["head_sha"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "Stale"):
            a4.analyze(self.reg, self.inv, self.data)

    def test_A6_new_head_preserves_A4_snapshot_only_if_linked_to_exact_ledger(self):
        for name in ("ArtDrift-Infinite-Art-Gallery", "GalleryDrift"):
            source = next(r for r in self.inv["repositories"] if r["name"] == name)
            prior = next(a["head_sha"] for a in self.data["apps"]
                         if a["repository"].endswith("/" + name))
            self.assertNotEqual(source["head_sha"], prior)
            self.assertEqual(source["a6_review"]["previous_inventory_sha"], prior)
            self.assertTrue(a4.pinned_historical_inventory_head(name, prior, source))
        tampered = next(r for r in self.inv["repositories"] if r["name"] == "GalleryDrift")
        tampered["a6_review"]["head_sha"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "Stale"):
            a4.analyze(self.reg, self.inv, self.data)

    def test_unregistered_crosswalk_never_masquerades_as_catalogued(self):
        row = next(f for f in self.data["findings"]
                   if f["repository"].endswith("/Android-Omni-Cleaner")
                   and f["cap_id"] == "CAP-0147")
        self.assertEqual(row["registry_state"], "NOT_ASSOCIATED")
        row["unmapped_crosswalk"] = False
        with self.assertRaisesRegex(ValueError, "Unadmitted"):
            a4.analyze(self.reg, self.inv, self.data)

    def test_pr_only_cannot_claim_main_sources(self):
        row = next(f for f in self.data["findings"] if f["grade"] == "UNMERGED_PR")
        row["source_paths"] = ["lib/phantom.dart"]
        with self.assertRaisesRegex(ValueError, "must not claim"):
            a4.analyze(self.reg, self.inv, self.data)

    def test_anna_cap_twins_are_one_implementation(self):
        row = next(f for f in self.data["findings"]
                   if f["cap_id"] == "CAP-0113" and f["repository"].endswith("Agenda-per-Anna"))
        row["source_paths"] = ["lib/duplicate_memory_writer.dart"]
        with self.assertRaisesRegex(ValueError, "duplicate scope"):
            a4.analyze(self.reg, self.inv, self.data)

    def test_no_false_completion_from_scoped_ci(self):
        r = a4.analyze(self.reg, self.inv, self.data)
        anna = next(v for v in r["association_rows"]
                    if v["app"] == "Agenda-per-Anna" and v["cap_id"] == "CAP-0102")
        self.assertEqual(anna["a4_result"], "PARTIAL_CI")
        self.assertEqual(anna["next_action"], "EXTEND_EXISTING_ONLY")
        notes = next(v for v in r["association_rows"]
                     if v["app"] == "Notes-Ecosistema" and v["cap_id"] == "CAP-0185")
        self.assertEqual(notes["catalogue_evidence_state"], "PROPOSTA")
        self.assertEqual(notes["a4_result"], "SCOPED_SOURCE")
        self.assertEqual(notes["next_action"], "DO_NOT_REIMPLEMENT_SCOPE")


if __name__ == "__main__":
    unittest.main()
