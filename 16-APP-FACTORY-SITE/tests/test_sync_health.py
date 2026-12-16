"""Schema and evidence guards for the derived Control Center sync health feed."""
import datetime
import json
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
P = SITE / "data/dashboard_sync_status.json"
HTML = SITE / "src/index.html"

class SyncHealthTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.status = json.loads(P.read_text(encoding="utf-8"))
        cls.html = HTML.read_text(encoding="utf-8")

    def test_schedule_and_first_full_audit_not_falsely_successful(self):
        s = self.status
        self.assertEqual(s["schemaVersion"], 1)
        self.assertEqual(s["automation"]["timezone"], "Europe/Rome")
        self.assertEqual(s["automation"]["daily_hour"], "08:00")
        self.assertEqual(s["last_full_audit"]["status"], "PARTIAL")
        self.assertIn("SOURCE_RECONCILIATION", s["last_full_audit"]["checkpoint"])
        self.assertIsNone(s["last_full_audit"]["completed_at"])
        self.assertIsNone(s["last_automated_run"])

    def test_per_section_freshness_is_source_specific(self):
        s = self.status
        required = {"repositories", "deploy", "portfolio", "capabilities",
                    "goldens", "donor", "ideas", "roadmap", "blockers", "fleet"}
        self.assertTrue(required.issubset(s["sections"]))
        states = {"OBSERVED", "HISTORICAL", "PENDING", "PARTIAL", "BLOCKED", "VERIFIED"}
        for k, item in s["sections"].items():
            with self.subTest(section=k):
                self.assertIn(item["state"], states)
                self.assertRegex(item["source_as_of"], r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
                self.assertTrue(item["source_url"].startswith("https://github.com/"))
                self.assertRegex(item["source_sha"], r"^[a-f0-9]{40}$")
                if item["last_verified_at"] is not None:
                    datetime.datetime.fromisoformat(item["last_verified_at"].replace("Z","+00:00"))
        snapshot = json.loads((SITE / "data/snapshot.json").read_text(encoding="utf-8"))
        self.assertEqual(s["sections"]["capabilities"]["source_as_of"], snapshot["catalogRegistryUpdatedAt"])
        self.assertEqual(snapshot["catalogAsOf"], "2026-11-08")
        self.assertEqual(s["sections"]["capabilities"]["source_sha"], snapshot["auditProvenance"]["canonicalCapBlob"])
        self.assertEqual(s["sections"]["fleet"]["source_as_of"], "2026-11-11")
        self.assertEqual(s["sections"]["repositories"]["source_as_of"], "2026-11-29")

    def test_never_exposes_private_repo_names_or_credentials(self):
        raw = P.read_text(encoding="utf-8")
        for value in ["desktop-tutorial","Cozy-game-nome-da-scegliere-",
                      "FrameLab-Google-AI-Studio","Audit-progetto",
                      "ghp_","github_pat_","sk-proj-"]:
            self.assertNotIn(value, raw)

    def test_dashboard_reads_feed_without_going_through_localstorage(self):
        self.assertIn("dashboard_sync_status.json", self.html)
        self.assertIn("function syncHealthPanel()", self.html)
        self.assertIn("async function loadSyncHealth()", self.html)
        self.assertIn("syncHealthPanel()", self.html)
        self.assertIn("appfactory-control-center-v1", self.html)

if __name__ == "__main__":
    unittest.main()
