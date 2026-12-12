"""A6.3: verified CI vs 48 genuinely unperformed physical acceptance tests."""
import json
import re
import unittest
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"12-CAPABILITY-E-IMPLEMENTAZIONI"
def load(filename):
    return json.loads((BASE/filename).read_text(encoding="utf-8"))

class A63Acceptance(unittest.TestCase):
    def setUp(self):
        self.audit=load("A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json")
        self.qa=load("A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json")
        self.reg=load("REGISTRO_CAPABILITY.json")

    def test_exact_head_workflows_and_artifacts(self):
        a=self.audit["a63"]
        self.assertEqual(a["checked_heads"]["art"],self.audit["a62"]["art"]["head"])
        self.assertEqual(a["checked_heads"]["gallery"],self.audit["a62"]["gallery"]["head"])
        self.assertEqual(len(a["checks"]),6)
        self.assertEqual({x["result"] for x in a["checks"]},{"PASS"})
        for x in a["checks"]:
            self.assertIn(str(x["run_id"]),x["run_url"])
            self.assertIn(x["repo"],x["run_url"])
        apps=self.qa["repos"]
        self.assertEqual(apps["ArtDrift"]["head"],a["checked_heads"]["art"])
        self.assertEqual(apps["GalleryDrift"]["head"],a["checked_heads"]["gallery"])
        self.assertEqual((apps["ArtDrift"]["android_run"],apps["GalleryDrift"]["android_run"]),
                         (48800586680,48800789622))
        self.assertEqual((apps["ArtDrift"]["android_conclusion"],apps["GalleryDrift"]["android_conclusion"]),("PASS","PASS"))
        self.assertRegex(apps["ArtDrift"]["artifact_name"],r"^ArtDrift-Android-ARM64-internal-")
        self.assertRegex(apps["GalleryDrift"]["artifact_name"],r"^GalleryDrift-ARM64-internal-")
        for app in ("ArtDrift","GalleryDrift"):
            self.assertGreater(apps[app]["artifact_bytes"],0)

    def test_exact_48_categorized_device_cases_none_claimed_as_passed(self):
        cases=self.qa["tests"]
        self.assertEqual(len(cases),48)
        self.assertEqual(len({x["id"] for x in cases}),48)
        self.assertEqual({x["id"] for x in cases if x["app"]=="GalleryDrift"},
                         {f"G-{i:02d}" for i in range(1,33)})
        self.assertEqual({x["id"] for x in cases if x["app"]=="ArtDrift"},
                         {f"A-{i:02d}" for i in range(1,17)})
        self.assertEqual(self.qa["results"]["total"],48)
        self.assertEqual((self.qa["results"]["gallery"],self.qa["results"]["art"]),(32,16))
        self.assertEqual(self.qa["results"]["not_run"],48)
        self.assertEqual(self.qa["results"]["passed"],0)
        self.assertFalse(self.qa["results"]["merge_allowed"])
        self.assertFalse(self.qa["results"]["store_ready"])
        for x in cases:
            self.assertEqual(x["status"],"NOT_RUN")
            self.assertIn(x["priority"],{"P0","P1","P2"})
            self.assertIsNone(x["device_id"])
            self.assertIsNone(x["apk_sha256"])
            self.assertIsNone(x["notes"])
            for k in ("title","steps","expected"):
                self.assertIsInstance(x[k],str)
                self.assertGreater(len(x[k]), 5 if k == "title" else 20)
            self.assertTrue(x["evidence_required"])

    def test_privacy_and_destructive_operations_fenced(self):
        self.assertTrue(any("sacrif" in x.lower() or "synth" in x.lower()
                            for x in self.qa["rules"]))
        self.assertTrue(any("signature" in x.lower() or "signature" in x.lower() or "firma" in x.lower()
                            for x in self.qa["rules"]))
        titles={x["id"]:x["title"] for x in self.qa["tests"]}
        for case in ("G-03","G-05","G-06","G-17","G-18","G-19",
                     "G-23","G-24","G-25","G-27","G-29","G-30",
                     "A-07","A-11","A-12","A-13","A-14"):
            self.assertIn(case,titles)
        self.assertEqual(self.audit["a63"]["device_qa"]["not_run"],48)
        self.assertEqual(self.audit["a63"]["physical_acceptance"],"NOT_VERIFIED")
        self.assertEqual(self.audit["a63"]["rights_certification"],"NOT_VERIFIED")
        self.assertEqual(self.audit["a63"]["store_acceptance"],"NOT_VERIFIED")

    def test_no_catalogue_or_main_promotion(self):
        self.assertEqual(len(self.reg["records"]),199)
        self.assertEqual(sum(len(x["app_states"]) for x in self.reg["records"]),441)
        self.assertEqual(self.audit["a63"]["feature_merges"],0)
        self.assertEqual(self.audit["a63"]["core_main_upgrade"],0)
        self.assertFalse(self.audit["a63"]["app_main_changed"])
        self.assertEqual(self.audit["a63"]["capability_promotions"],0)
        for k in ("art","gallery"):
            self.assertTrue(self.audit["a62"][k]["draft"])
            self.assertFalse(self.audit["a62"][k]["merged"])

if __name__=="__main__":
    unittest.main()
