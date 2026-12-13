"""A6.4: Gallery background index must require explicit opt-in; device QA remains open."""
import json
import re
import unittest
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]/"12-CAPABILITY-E-IMPLEMENTAZIONI"
def load(filename):
    return json.loads((BASE/filename).read_text(encoding="utf-8"))

class A64Privacy(unittest.TestCase):
    def setUp(self):
        self.audit=load("A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json")
        self.qa=load("A63_ART_GALLERY_PHYSICAL_QA_MATRIX_2026-12-12.json")
        self.reg=load("REGISTRO_CAPABILITY.json")

    def test_explicit_background_consent_and_no_silent_resumption(self):
        a=self.audit["a64"]
        self.assertEqual(a["repo"],"riccardopinato/GalleryDrift")
        self.assertEqual(a["pr"],12)
        self.assertRegex(a["head_at_review"],r"^[0-9a-f]{40}$")
        self.assertEqual(a["default_before"],"IMPLICIT_ON_PREF_MISSING")
        self.assertEqual(a["default_after"],"OFF_UNLESS_EXPLICIT_SAVED_TRUE")
        self.assertEqual(a["consent"],"USER_CONFIRMED_SETTINGS_DIALOG_6_LANGUAGES_PLUS_VERSIONED_CONSENT_V1")
        self.assertEqual(a["consent_key"],"gallerydrift.autotag.consent.v1")
        self.assertEqual(a["legacy_true_behavior"],"NOT_TRUSTED_RECONFIRM_REQUIRED")
        self.assertEqual(a["worker_cache"],"RELOAD_SHARED_PREFERENCES_BEFORE_EACH_AUTOMATIC_JOB")
        self.assertEqual(a["legacy_jobs"],"CANCEL_IF_ENABLED_PREF_OR_CONSENT_V1_MISSING")
        self.assertEqual(a["disable_behavior"],"SAVE_FALSE_BEFORE_CANCEL_TAG")
        self.assertEqual(a["enable_failure"],"ROLLBACK_TO_FALSE")
        self.assertEqual(a["manual_photo_analysis"],"FOREGROUND_EXPLICIT_MAX_48_NO_PERIODIC_WORK")
        self.assertEqual(a["visual_index_deletion"],"USER_CONFIRMED_LOCAL_LABEL_CLEAR_NOT_MEDIA_DELETE")
        self.assertEqual(a["labels_on_disable"],"RETAIN_UNTIL_EXPLICIT_CLEAR")
        self.assertEqual(len(a["code_paths"]),4)
        self.assertEqual(a["test_paths"],["test/background_indexer_privacy_test.dart"])

    def test_exact_head_ci_pass_and_release_still_blocked(self):
        a=self.audit["a64"]
        self.assertEqual(a["android_ci_conclusion"],"PASS")
        self.assertEqual(a["android_ci_run"],48975435408)
        self.assertEqual(a["head_verified"],"9879d081a2acdc32bbd64817f4cf2c7038b71d0c")
        self.assertIn(str(a["android_ci_run"]),a["android_ci_url"])
        self.assertEqual(a["android_artifact"]["id"],16617113798)
        self.assertGreater(a["android_artifact"]["zip_bytes"],17000000)
        self.assertEqual(a["android_artifact"]["signature"],"INTERNAL_TEST_NOT_STABLE_RELEASE")
        self.assertEqual(a["device_tests_executed"],0)
        self.assertEqual(a["gate"],"CI_GREEN_SOURCE_ONLY_DEVICE_HOLD")
        self.assertFalse(a["merged"])
        self.assertTrue(a["pr_still_draft"])
        self.assertTrue(a["main_unchanged"])
        self.assertFalse(a["play_ready"])
        self.assertEqual(a["physical_acceptance"],"NOT_RUN")
        self.assertTrue(a["source_only_not_released"])
        self.assertEqual(a["capability_promotions"],0)

    def test_all_48_qa_cases_remain_unperformed(self):
        tests=self.qa["tests"]
        self.assertEqual(len(tests),48)
        self.assertTrue(all(x["status"]=="NOT_RUN" for x in tests))
        self.assertEqual(self.qa["results"]["not_run"],48)
        self.assertEqual(self.qa["results"]["passed"],0)
        self.assertFalse(self.qa["results"]["merge_allowed"])
        self.assertEqual(self.qa["a64_privacy_gate"]["required_cases"],
                         ["G-23","G-24","G-25","G-27","G-32"])
        g23=next(x for x in tests if x["id"]=="G-23")
        self.assertIn("Default OFF",g23["expected"])
        self.assertIn("48",g23["expected"])
        self.assertIn("consenso",g23["steps"])
        g24=next(x for x in tests if x["id"]=="G-24")
        self.assertIn("cancelByTag",g24["expected"])
        self.assertIn("etichette",g24["expected"])

    def test_canonical_cap_catalog_not_promoted(self):
        self.assertEqual(len(self.reg["records"]),199)
        self.assertEqual(sum(len(x["app_states"]) for x in self.reg["records"]),441)

if __name__=="__main__":
    unittest.main()
