"""Regression tests for the 29 Nov snapshot refresh and browser status messaging."""
import datetime
import json
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
SNAPSHOT = SITE / "data" / "snapshot.json"
HTML = SITE / "src" / "index.html"
PRIVATE_REPO_NAMES = {"desktop-tutorial", "Cozy-game-nome-da-scegliere-",
                      "FrameLab-Google-AI-Studio", "Audit-progetto"}


class SiteFreshnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
        cls.html = HTML.read_text(encoding="utf-8")

    def test_snapshot_dates_do_not_promote_historical_catalog(self):
        item = self.snapshot
        date = datetime.datetime.fromisoformat(item["generatedAt"].replace("Z", "+00:00"))
        observed = datetime.datetime.fromisoformat(item["repoObservedAt"].replace("Z", "+00:00"))
        self.assertGreaterEqual(date, datetime.datetime(2026, 11, 29, tzinfo=datetime.timezone.utc))
        self.assertLessEqual(observed, date)
        self.assertEqual(item["catalogAsOf"], "2026-11-08")
        self.assertIn("HISTORICAL_CATALOG_EVIDENCE_UNCHANGED", item["catalogSourceStatus"])
        self.assertEqual(item["factoryBaseline"]["goldenIndex"], "31")
        self.assertIn("PARTIAL SOURCE AUDIT", item["completeness"])

    def test_public_repo_heads_have_evidence_without_private_names(self):
        item = self.snapshot
        obs = item["data"]["repoObservations"]
        self.assertEqual(len(obs), item["repoPublicCount"])
        self.assertGreaterEqual(len(obs), 37)
        self.assertFalse(PRIVATE_REPO_NAMES.intersection(obs))
        for name, value in obs.items():
            with self.subTest(repo=name):
                self.assertRegex(value["sha"], r"^[0-9a-f]{40}$")
                self.assertEqual(value["at"], item["repoObservedAt"])
                self.assertEqual(value["url"],
                                 "https://github.com/riccardopinato/" + name + "/commit/" + value["sha"])

    def test_refresh_button_reads_all_sources_and_discloses_freshness(self):
        content = self.html
        self.assertIn("function refreshAllSources(isManual=false)", content)
        self.assertIn("Promise.all([syncGitHub(),loadDeployHub(),loadFleetStatus(),loadSyncHealth()])", content)
        self.assertIn("$('#syncTop').onclick=()=>refreshAllSources(true)", content)
        self.assertIn("render();refreshAllSources(false)", content)
        self.assertIn("db.lastRemoteSync?.catalogAsOf", content)
        self.assertIn("db.lastRemoteSync?.repoObservedAt", content)
        self.assertNotIn("Snapshot letto: ${changed} record aggiornati", content)
        self.assertIn("appfactory-control-center-v1", content)
        self.assertIn("function syncHealthPanel()", content)
        self.assertIn("function loadSyncHealth()", content)


if __name__ == "__main__":
    unittest.main()
