"""A6.2: versioned branch-reconciliation evidence, never runtime/Store certification."""
import json
import unittest
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"12-CAPABILITY-E-IMPLEMENTAZIONI"
def load(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))

class A62Reconciliation(unittest.TestCase):
    def setUp(self):
        self.audit=load("A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json")
        self.registry=load("REGISTRO_CAPABILITY.json")

    def test_histories_preserved_and_no_admission(self):
        a=self.audit["a62"]
        self.assertEqual(self.audit["a61"]["source_prs"][0]["head"],
                         "2504a1f7e5fc001e0dbce9de49e72834705454cf")
        self.assertEqual(self.audit["a61"]["source_prs"][1]["head"],
                         "401569956bbe18817e6c93c0a26979b2913c19e5")
        self.assertEqual(a["feature_merges"],0)
        self.assertEqual(a["cap_state_promotions"],0)
        self.assertEqual(a["cross"]["other_app_pr_merges"],0)
        self.assertTrue(a["cross"]["gallery_main_unchanged"])
        self.assertTrue(a["cross"]["art_main_unchanged"])
        self.assertEqual(len(self.registry["records"]),199)
        self.assertEqual(sum(len(x["app_states"]) for x in self.registry["records"]),441)

    def test_two_parent_reconciliation_and_exact_scope(self):
        a=self.audit["a62"]
        self.assertEqual((a["art"]["pr"],a["gallery"]["pr"]),(136,12))
        self.assertEqual((a["art"]["files_changed_from_main"],
                          a["gallery"]["files_changed_from_main"]),(3,27))
        for name in ("art","gallery"):
            p=a[name]
            self.assertEqual(len(p["parents"]),2)
            self.assertEqual(p["head"],self.audit["a62"][name]["head"])
            self.assertEqual(p["parents"][1],p["base_main"])
            self.assertEqual(p["behind_main"],0)
            self.assertTrue(p["mergeable"])
            self.assertTrue(p["draft"])
            self.assertFalse(p["merged"])
            self.assertNotEqual(p["parents"][0],p["parents"][1])
            self.assertTrue(p["ci_runs"])
            self.assertTrue(all(x["conclusion"] in ("PASS","IN_PROGRESS","FAIL")
                                for x in p["ci_runs"]))
            self.assertTrue(p["remaining"])
        self.assertEqual(len(a["art"]["source_only_files"]),3)
        self.assertEqual({x["path"] for x in a["gallery"]["overlaps_resolved"]},
                         {"README.md","lib/screens/photo_detail.dart",
                          "lib/widgets/local_photo.dart","pubspec.yaml"})

    def test_no_false_release_while_ci_in_progress(self):
        a=self.audit["a62"]
        for name in ("art","gallery"):
            p=a[name]
            self.assertTrue(p["draft"])
            self.assertFalse(p["merged"])
            self.assertFalse(any("physical" in str(r).lower() and "PASS" in str(r)
                                 for r in p.get("ci_runs",[])))

if __name__=="__main__":
    unittest.main()
