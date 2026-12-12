"""A4.3: all 132 residual CAP/app pairs audited without false product admission."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import a43_source_audit as scoped

BASE = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"


def fixture():
    def read(name):
        return json.loads((BASE / name).read_text(encoding="utf-8"))
    return [read(n) for n in (
        "REGISTRO_CAPABILITY.json",
        "SOURCE_INVENTORY.json",
        "A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json",
        "A42_PROPOSAL_SOURCE_EVIDENCE_2026-12-11.json",
        "A43_ANNA_REMAINING_2026-12-11.json",
        "A43_NOTES_REMAINING_2026-12-11.json",
    )]


class A43FullResidualAudit(unittest.TestCase):
    def setUp(self):
        self.payload = fixture()

    def audit(self):
        return scoped.audit(*self.payload)

    def test_exact_132_cover_all_207_without_new_status_or_product_approval(self):
        result = self.audit()
        c = result["counts"]
        self.assertEqual(c["cap_records"], 199)
        self.assertEqual(c["canonical_all_app_associations"], 441)
        self.assertEqual(c["scoped_three_app_associations"], 207)
        self.assertEqual(c["previous_A4_A42_reviewed"], 75)
        self.assertEqual(c["wave_A43_reviewed"], 132)
        self.assertEqual(c["all_reviewed"], 207)
        self.assertEqual(c["historical_status_changes"], 0)
        self.assertEqual(c["new_proposals_approved"], 0)
        self.assertEqual(c["physical_device_passes_claimed"], 0)
        self.assertEqual(c["new_proposals"], 84)
        self.assertEqual(c["new_historical"], 48)
        self.assertEqual(c["by_app"], {
            "Agenda-per-Anna": 61, "Notes-Ecosistema": 71,
        })
        self.assertEqual(c["grades"], {
            "ADJACENT_NOT_CAP": 57,
            "NO_DIRECT_EVIDENCE": 33,
            "PARTIAL_SCOPE_AND_CI": 10,
            "SCOPED_CODE_AND_CI": 32,
        })
        self.assertEqual(len(result["rows"]), 207)

    def test_notes_needles_not_admitted_as_android_device_pass(self):
        x = next(r for r in self.payload[5]["records"] if r["id"] == "CAP-0033")
        self.assertEqual(x["grade"], "PARTIAL_SCOPE_AND_CI")
        self.assertIn("device", x["remaining_gate"].lower())
        self.assertEqual(x["state"], "SOURCE_REPORTED")

    def test_notes_sync_conflict_is_not_crdt(self):
        x = next(r for r in self.payload[5]["records"] if r["id"] == "CAP-0167")
        self.assertEqual(x["grade"], "ADJACENT_NOT_CAP")
        self.assertIn("CRDT", x["remaining_gate"])
        match = next(r for r in self.audit()["rows"] if r["app"] == "Notes-Ecosistema" and r["cap_id"] == "CAP-0167")
        self.assertEqual(match["safe_action"], "DO_NOT_ASSERT_IMPLEMENTED")

    def test_anna_outbound_calendar_is_not_caldav(self):
        x = next(r for r in self.payload[4]["records"] if r["id"] == "CAP-0169")
        self.assertEqual(x["grade"], "ADJACENT_NOT_CAP")
        self.assertIn("CalDAV", x["remaining_gate"])

    def test_missing_case_is_a_real_coverage_failure(self):
        self.payload[5]["records"].pop()
        self.payload[5]["screened_associations"] -= 1
        with self.assertRaisesRegex(ValueError, "132 residual"):
            self.audit()

    def test_forged_main_sha_is_rejected(self):
        self.payload[5]["head_sha"] = "f" * 40
        with self.assertRaisesRegex(ValueError, "source HEAD"):
            self.audit()

    def test_already_reviewed_case_cannot_be_double_counted(self):
        record = self.payload[4]["records"][0]
        record["id"] = "CAP-0014"
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.audit()

    def test_source_free_does_not_assert_implementation_or_absence(self):
        x = next(r for r in self.payload[5]["records"] if r["id"] == "CAP-0199")
        self.assertEqual(x["grade"], "NO_DIRECT_EVIDENCE")
        self.assertIsNone(x["source_path"])
        self.assertIsNone(x["test_path"])
        self.assertIn("Non certificare assenza", x["remaining_gate"])
        x["source_path"] = "flutter_app/lib/src/domain/sync.dart"
        with self.assertRaisesRegex(ValueError, "Unproven path"):
            self.audit()

    def test_historical_states_are_immutable_during_screen(self):
        x = next(r for r in self.payload[4]["records"] if r["id"] == "CAP-0001")
        self.assertEqual(x["state"], "CI_VERIFIED")
        x["canonical_state_unchanged"] = "RELEASE"
        with self.assertRaisesRegex(ValueError, "Historical CAP status changed"):
            self.audit()

    def test_adjacency_never_promoted_to_full_cap(self):
        result = self.audit()
        row = next(r for r in result["rows"] if r["app"] == "Agenda-per-Anna"
                   and r["cap_id"] == "CAP-0169")
        self.assertEqual(row["safe_action"], "DO_NOT_ASSERT_IMPLEMENTED")
        self.assertEqual(row["canonical_state"], "PROPOSTA")


if __name__ == "__main__":
    unittest.main()
