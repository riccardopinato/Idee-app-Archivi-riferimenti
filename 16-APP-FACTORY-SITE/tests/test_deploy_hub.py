"""Guards for the public Deploy Hub snapshot and non-destructive SPA integration."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "deploy_hub.json"
HTML = ROOT / "src" / "index.html"
PRIVATE = {"desktop-tutorial", "Cozy-game-nome-da-scegliere-",
           "FrameLab-Google-AI-Studio", "Audit-progetto"}
ALLOWED_EVIDENCE = {"VERCEL_READY", "DOCUMENTED_CANONICAL",
                    "DOCUMENTED_TARGET", "GITHUB_RELEASE_ASSET",
                    "ARTIFACT_EXISTS", "HISTORICAL_LINK_UNVERIFIED"}


class DeployHubTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))
        cls.html = HTML.read_text(encoding="utf-8")

    def test_schema_date_and_public_scope(self):
        d = self.data
        self.assertEqual(d["schemaVersion"], 1)
        self.assertEqual(d["sourceRepository"], "riccardopinato/Idee-app-Archivi-riferimenti")
        self.assertRegex(d["asOf"], r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
        self.assertRegex(d["factoryBaselineSha"], r"^[0-9a-f]{40}$")
        self.assertTrue(d["scope"].startswith("Only public"))
        self.assertGreaterEqual(len(d["apps"]), 30)
        names = [x["repo"] for x in d["apps"]]
        self.assertEqual(len(names), len(set(names)))
        self.assertFalse(PRIVATE.intersection(names))

    def test_links_and_evidence(self):
        for app in self.data["apps"]:
            with self.subTest(repo=app["repo"]):
                for key in ["repoUrl", "actionsUrl", "releasesUrl"]:
                    self.assertTrue(app[key].startswith("https://github.com/riccardopinato/"))
                for item in app["web"] + app["packages"]:
                    uri = urlparse(item["url"])
                    self.assertEqual(uri.scheme, "https")
                    self.assertTrue(uri.hostname == "github.com" or
                                    uri.hostname == "riccardopinato.github.io" or
                                    uri.hostname == "vercel.app" or
                                    uri.hostname.endswith(".vercel.app"))
                    self.assertIn(item["evidence"], ALLOWED_EVIDENCE)
                    if item.get("expiresOn"):
                        self.assertRegex(item["expiresOn"], r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
                        self.assertEqual(item["kind"], "ACTIONS_ARTIFACT")
                    if item["evidence"] == "ARTIFACT_EXISTS":
                        self.assertEqual(item["kind"], "ACTIONS_ARTIFACT")

    def test_ui_keeps_existing_storage_and_snapshot(self):
        self.assertIn("['deploy','↗','Deploy Hub']", self.html)
        self.assertIn("deploy:deployPage", self.html)
        self.assertIn("function bindDeployHubControls()", self.html)
        self.assertIn("Promise.all([syncGitHub(),loadDeployHub(),loadFleetStatus(),loadSyncHealth()])", self.html)
        self.assertIn("appfactory-control-center-v1", self.html)
        self.assertIn("REMOTE_SNAPSHOT", self.html)
        self.assertNotIn("PRIVATE_GITHUB_TOKEN", self.html)


if __name__ == "__main__":
    unittest.main()
