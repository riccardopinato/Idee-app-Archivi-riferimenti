"""Nov 29 Factory Control Center audit and accessibility regression guards."""
import json
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
SNAPSHOT = SITE / "data/snapshot.json"
STATUS = SITE / "data/dashboard_sync_status.json"
HTML = SITE / "src/index.html"

class DashboardAudit20261129Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
        cls.status = json.loads(STATUS.read_text(encoding="utf-8"))
        cls.html = HTML.read_text(encoding="utf-8")

    def test_exact_canonical_registry_counts(self):
        data = self.snapshot["data"]
        audit = self.snapshot["auditProvenance"]
        self.assertEqual(len(data["goldens"]), 63)
        self.assertEqual(len(set(x["registry_id"] for x in data["goldens"])), 63)
        self.assertEqual(audit["goldenAdded"], 2)
        self.assertEqual(len(data["capabilities"]), 441)
        self.assertEqual(audit["capRows"], 199)
        self.assertEqual(audit["capDifferences"], 0)
        self.assertEqual(len(data["passports"]), 20)
        self.assertEqual(len(data["projects"]), 29)
        self.assertEqual(len(data["ideaItems"]), 32)
        self.assertEqual(len(set(x["id"] for x in data["ideaItems"])), 32)
        self.assertIn("UTIL-20261126-01", {x["id"] for x in data["ideaItems"]})
        self.assertIn("AUDMAIL-20261126-03", {x["id"] for x in data["ideaItems"]})
        self.assertEqual(len(data["repoObservations"]), 37)
        self.assertEqual(len(self.status["sections"]), 10)

    def test_queue_is_separate_from_user_editable_roadmap(self):
        tasks = self.snapshot["data"]["programQueue"]["tasks"]
        self.assertEqual(len(tasks), 57)
        self.assertEqual(sum(t["status"]=="VERIFIED" for t in tasks), 35)
        self.assertEqual(sum(t["status"]=="PLANNED" for t in tasks), 21)
        blocked = [t for t in tasks if t["status"]=="BLOCKED"]
        self.assertEqual([x["id"] for x in blocked], ["X10-008"])
        self.assertIn("canonicalQueuePanel()", self.html)
        self.assertIn("canonicalBlockerPanel()", self.html)
        self.assertIn("if(remote.data.programQueue)db.programQueue=remote.data.programQueue", self.html)
        self.assertIn("appfactory-control-center-v1", self.html)

    def test_font_scale_persists_without_browser_zoom_or_reset(self):
        html = self.html
        for txt in ['value="1"', 'value="1.15"', 'value="1.3"', 'value="1.45"']:
            self.assertIn(txt, html)
        self.assertIn("--type-scale:1.15", html)
        self.assertIn("font-size:calc(", html)
        self.assertIn('id="fontScaleSelect"', html)
        self.assertIn('id="fontScaleSettings"', html)
        self.assertIn("function normalizedFontScale()", html)
        self.assertIn("function changeFontScale(value)", html)
        self.assertIn("db.preferences.fontScale=n", html)
        self.assertIn("function render(){document.documentElement.style.setProperty", html)
        self.assertNotIn("localStorage.clear()", html)

    def test_dates_are_evidence_scoped(self):
        s=self.snapshot
        self.assertEqual(s["catalogAsOf"], "2026-11-08")
        self.assertEqual(s["goldenRegistryAsOf"], "2026-11-27")
        self.assertEqual(s["ideasInboxAsOf"], "2026-11-26")
        self.assertEqual(self.status["last_full_audit"]["status"], "PARTIAL")
        self.assertIsNone(self.status["last_full_audit"]["completed_at"])
        self.assertEqual(self.status["sections"]["fleet"]["state"], "HISTORICAL")
        self.assertNotIn("CERTIFIED", s["data"]["projects"][-1]["status"])

if __name__ == "__main__":
    unittest.main()
