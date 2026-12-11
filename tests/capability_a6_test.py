"""A6: Art/Gallery source crosswalk integrity and core pin gate (audit only)."""
import json
import re
import unittest
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"12-CAPABILITY-E-IMPLEMENTAZIONI"
def load(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))

class A6CrossRepo(unittest.TestCase):
    def setUp(self):
        self.audit=load("A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json")
        self.before=load("A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json")
        self.inventory=load("SOURCE_INVENTORY.json")
        self.catalog=load("REGISTRO_CAPABILITY.json")

    def test_all_ten_A4_findings_in_main_or_unmerged_pr(self):
        expected={r["id"] for r in self.before["findings"]
                  if r["app"] in ("Art","Gallery")}
        rows=self.audit["rows"]
        actual={r["id"] for r in rows}
        self.assertEqual(len(expected),10)
        self.assertEqual(len(rows),10)
        self.assertEqual(actual,expected)
        self.assertEqual(len([r for r in rows if r["repository"].endswith("/GalleryDrift")]),5)
        self.assertEqual(len([r for r in rows if r["repository"].endswith("/ArtDrift-Infinite-Art-Gallery")]),5)
        for row in rows:
            expected_sha=(self.audit["main"]["art"]["sha"]
                          if row["repository"].endswith("/ArtDrift-Infinite-Art-Gallery")
                          else self.audit["main"]["gallery"]["sha"])
            self.assertEqual(row["main_sha"],expected_sha)
            self.assertFalse(row["full_capability_certified"])
            self.assertFalse(row["device_verified"])
            self.assertFalse(row["release_verified"])
            self.assertFalse(row["product_admission"])
            if row["grade"]=="PR_ONLY_NOT_IN_MAIN":
                self.assertFalse(row["scoped_source_present_on_main"])
                self.assertTrue(row["pr_url"])
                self.assertEqual(row["source_paths"],[])
            else:
                self.assertTrue(row["scoped_source_present_on_main"])
                self.assertTrue(row["source_paths"])
                self.assertTrue(row["test_paths"])
                for url in row["source_urls"]+row["test_urls"]:
                    self.assertIn(expected_sha,url)

    def test_same_new_art_core_tree_but_gallery_still_uses_old_pin(self):
        c=self.audit["core"]
        self.assertRegex(c["consumer_pin"],r"^[0-9a-f]{40}$")
        self.assertEqual(c["latest_core_commit"],c["candidate_pr"]["new_pin"])
        self.assertNotEqual(c["consumer_core_tree"],c["latest_core_tree"])
        self.assertEqual(c["art_main_core_tree"],c["latest_core_tree"])
        self.assertEqual(c["candidate_pr"]["number"],30)
        self.assertEqual(c["candidate_pr"]["state"],"DRAFT_DO_NOT_MERGE")
        self.assertFalse(c["upgrade_allowed_without_consumer_ci"])
        self.assertEqual(len(c["changed_paths"]),3)

    def test_prs_are_draft_outdated_and_no_main_inference(self):
        prs=self.audit["pull_requests"]
        self.assertEqual({(p["repository"],p["number"]) for p in prs},
            {("riccardopinato/ArtDrift-Infinite-Art-Gallery",136),
             ("riccardopinato/GalleryDrift",12)})
        for pr in prs:
            self.assertEqual(pr["state"],"OPEN_DRAFT")
            self.assertFalse(pr["mergeable"])
            self.assertGreater(pr["ahead_of_main"],0)
            self.assertGreater(pr["behind_main"],0)
        self.assertEqual(self.audit["counts"]["new_implementation_certifications"],0)
        self.assertEqual(self.audit["counts"]["new_cap_app_associations"],0)

    def test_a61_exact_head_core_ci_and_all_pr_acceptance_gates(self):
        a=self.audit["a61"]
        self.assertEqual(a["consumer_pr"]["number"],30)
        self.assertEqual(a["consumer_pr"]["head"],self.audit["core"]["candidate_pr"]["head"])
        self.assertEqual(a["consumer_pr"]["ci"],"PASS")
        self.assertEqual(a["consumer_pr"]["run_id"],48774957539)
        self.assertTrue(a["consumer_pr"]["draft"])
        self.assertFalse(a["consumer_pr"]["merged"])
        self.assertFalse(a["consumer_pr"]["main_changed"])
        self.assertEqual(self.audit["core"]["candidate_pr"]["consumer_ci"],"PASS")
        self.assertIn("48774957539",self.audit["core"]["candidate_pr"]["consumer_ci_url"])
        self.assertEqual({x["number"] for x in a["source_prs"]},{12,136})
        self.assertEqual({x["number"]:len(x["gates"]) for x in a["source_prs"]},{12:5,136:4})
        for pr in a["source_prs"]:
            self.assertTrue(pr["draft"])
            self.assertFalse(pr["merged"])
            self.assertEqual(len({x["id"] for x in pr["gates"]}),len(pr["gates"]))
            self.assertTrue(any(x["severity"]=="BLOCKER" for x in pr["gates"]))
        self.assertEqual(a["unchanged_counts"]["caps"],199)
        self.assertEqual(a["unchanged_counts"]["app_cap_associations"],441)
        self.assertEqual(a["device"],"NOT_VERIFIED")
        self.assertEqual(a["release"],"NOT_VERIFIED")

    def test_canonical_cap42_research_only_and_inventory_pinned(self):
        cap42=next(r for r in self.catalog["records"] if r["id"]=="CAP-0042")
        meta=cap42["a6_artdrift_research_crosswalk"]
        self.assertEqual(meta["repository"],self.audit["main"]["art"]["repository"])
        self.assertEqual(meta["source_sha"],self.audit["main"]["art"]["sha"])
        self.assertFalse(meta["admission_to_app_states"])
        self.assertFalse(meta["capability_complete"])
        self.assertNotIn("ArtDrift-Infinite-Art-Gallery",cap42["app_states"])
        self.assertNotIn("GalleryDrift",cap42["app_states"])
        self.assertEqual(len(self.catalog["records"]),199)
        self.assertEqual(sum(len(x["app_states"]) for x in self.catalog["records"]),441)
        for kind,name in [("art","ArtDrift-Infinite-Art-Gallery"),("gallery","GalleryDrift")]:
            x=next(r for r in self.inventory["repositories"] if r["name"]==name)
            self.assertEqual(x["head_sha"],self.audit["main"][kind]["sha"])
            self.assertEqual(x["a6_review"]["ci_last_observed"],"PASS")
            self.assertTrue(x["a6_review"]["physical_device_not_verified"])

if __name__=="__main__":
    unittest.main()
