import copy
import json
import unittest
from pathlib import Path

from scripts.context_fleet import FLEET, reconcile, validate


class ContextFleetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FLEET.read_text(encoding="utf-8"))

    def test_35_slot_evidence_integrity(self):
        s = validate(self.data)
        self.assertEqual(s["total"], 35)
        self.assertEqual(s["public"], 32)
        self.assertEqual(s["private"], 3)
        self.assertEqual(s["bot_pr_verified"], 1)
        self.assertEqual(s["schedule_verified"], 0)

    def test_dynamic_scope_and_invalid_visibility(self):
        d = copy.deepcopy(self.data)
        removed = d["repositories"].pop(next(i for i, r in enumerate(d["repositories"]) if r["visibility"] == "private"))
        for k in ("total", "private", "workflow_installed", "config_verified"):
            d["summary"][k] -= 1
        for key in ("bot_pr_verified", "schedule_verified", "dispatch_verified"):
            d["summary"][key] -= int(removed[key])
        d["summary"]["known_create_pr_blocked"] -= int(removed["state"] == "BLOCKED_PR_PERMISSION")
        d["summary"]["runtime_not_verified"] -= int(removed["last_snapshot_event"] is None)
        self.assertEqual(validate(d)["total"], 34)
        d["repositories"][0]["visibility"] = "unknown"
        with self.assertRaises(ValueError):
            validate(d)

    def test_private_references_redacted(self):
        for record in self.data["repositories"]:
            if record["visibility"] == "private":
                self.assertIsNone(record["repository"])
                self.assertIsNone(record["source_sha"])
                self.assertIsNone(record["source_url"])
                self.assertIsNone(record["last_snapshot_run"])

    def test_block_forged_cron_success(self):
        d = copy.deepcopy(self.data)
        row = next(x for x in d["repositories"] if x["id"] == "180FlipCharge")
        row["schedule_verified"] = True
        with self.assertRaises(ValueError):
            validate(d)

    def test_block_fake_pr_proof(self):
        d = copy.deepcopy(self.data)
        row = next(x for x in d["repositories"] if x["id"] == "AppLab")
        row["bot_pr_verified"] = True
        with self.assertRaises(ValueError):
            validate(d)

    def test_no_op_does_not_change_data(self):
        x = reconcile(self.data, [], "2026-11-11T17:30:00Z")
        self.assertEqual(x, self.data)

    def test_pr_actor_is_mandatory(self):
        data = copy.deepcopy(self.data)
        obs = [{"id":"AppLab","event":"workflow_dispatch","result":"success",
                "run_url":"https://github.com/riccardopinato/AppLab/actions/runs/7",
                "pr_url":"https://github.com/riccardopinato/AppLab/pull/3","author":"untrusted"}]
        with self.assertRaises(ValueError):
            reconcile(data, obs, "2026-11-11T17:30:00Z")

    def test_valid_receipt_appends_history(self):
        obs = [{"id":"AppLab","event":"workflow_dispatch","result":"success",
                "run_url":"https://github.com/riccardopinato/AppLab/actions/runs/7"}]
        got = reconcile(self.data, obs, "2026-11-11T17:30:00Z")
        row = next(x for x in got["repositories"] if x["id"] == "AppLab")
        self.assertTrue(row["dispatch_verified"])
        self.assertFalse(row["schedule_verified"])
        self.assertEqual(len(got["history"]), 1)
        self.assertEqual(reconcile(got, obs, "2026-11-11T17:30:00Z"), got)

    def test_successful_events_remain_historical_after_failures_and_push(self):
        def receipt(event, result, run, **extra):
            return {"id": "AppLab", "event": event, "result": result,
                    "run_url": f"https://github.com/riccardopinato/AppLab/actions/runs/{run}", **extra}

        date = "2026-11-11T17:30:00Z"
        cases = [
            [receipt("schedule", "success", 101), receipt("schedule", "failure", 102, reason="PR_CREATE_DENIED")],
            [receipt("schedule", "success", 101), receipt("push", "success", 103)],
            [receipt("schedule", "success", 101), receipt("workflow_dispatch", "success", 104)],
            [receipt("schedule", "success", 101), receipt("workflow_dispatch", "success", 104),
             receipt("schedule", "success", 105)],
            [receipt("workflow_dispatch", "success", 106), receipt("workflow_dispatch", "failure", 107)],
            [receipt("workflow_dispatch", "success", 106), receipt("schedule", "success", 108)],
        ]
        for receipts in cases:
            with self.subTest(receipts=receipts):
                got = self.data
                for item in receipts:
                    old = got
                    got = reconcile(got, [item], date)
                    self.assertEqual(len(got["history"]), len(old.get("history", [])) + 1)
                    self.assertEqual(reconcile(got, [item], date), got)
                self.assertEqual(reconcile(self.data, receipts, date), got)
                row = next(x for x in got["repositories"] if x["id"] == "AppLab")
                self.assertEqual(row["last_snapshot_run"], receipts[-1]["run_url"])
                self.assertEqual(row["last_snapshot_result"], receipts[-1]["result"])
                self.assertEqual(row["schedule_verified"], any(
                    x["event"] == "schedule" and x["result"] == "success" for x in receipts))
                self.assertEqual(row["dispatch_verified"], any(
                    x["event"] == "workflow_dispatch" and x["result"] == "success" for x in receipts))
                self.assertEqual(row["state"] == "BLOCKED_PR_PERMISSION",
                                 receipts[-1].get("reason") == "PR_CREATE_DENIED")

    def test_permission_block_preserves_prior_bot_pr_and_schedule_proof(self):
        receipts = [{"id": "btrader", "event": "schedule", "result": "success",
                     "run_url": "https://github.com/riccardopinato/btrader/actions/runs/909"},
                    {"id": "btrader", "event": "schedule", "result": "failure",
                     "reason": "PR_CREATE_DENIED",
                     "run_url": "https://github.com/riccardopinato/btrader/actions/runs/910"}]
        got = reconcile(self.data, receipts, "2026-11-11T17:30:00Z")
        row = next(x for x in got["repositories"] if x["id"] == "btrader")
        self.assertTrue(row["bot_pr_verified"])
        self.assertTrue(row["schedule_verified"])
        self.assertEqual(row["state"], "BLOCKED_PR_PERMISSION")
        self.assertEqual(row["last_snapshot_result"], "failure")
        self.assertEqual(got["summary"]["known_create_pr_blocked"],
                         self.data["summary"]["known_create_pr_blocked"] + 1)

    def test_failure_does_not_certify_dispatch(self):
        obs = [{"id": "AppLab", "event": "workflow_dispatch", "result": "failure",
                "run_url": "https://github.com/riccardopinato/AppLab/actions/runs/201"}]
        got = reconcile(self.data, obs, "2026-11-11T17:30:00Z")
        row = next(x for x in got["repositories"] if x["id"] == "AppLab")
        self.assertFalse(row["dispatch_verified"])
        row["dispatch_verified"] = True
        got["summary"]["dispatch_verified"] += 1
        with self.assertRaises(ValueError):
            validate(got)

    def test_legacy_success_retains_evidence_on_next_attempt(self):
        first = {"id": "AppLab", "event": "schedule", "result": "success",
                 "run_url": "https://github.com/riccardopinato/AppLab/actions/runs/301"}
        second = {"id": "AppLab", "event": "push", "result": "success",
                  "run_url": "https://github.com/riccardopinato/AppLab/actions/runs/302"}
        got = reconcile(self.data, [first], "2026-11-11T17:30:00Z")
        got.pop("history")  # legacy snapshot, direct current success still proves the flag
        validate(got)
        got = reconcile(got, [second], "2026-11-11T17:31:00Z")
        self.assertTrue(next(x for x in got["repositories"] if x["id"] == "AppLab")["schedule_verified"])

    def test_cross_repo_history_cannot_support_historical_flag(self):
        first = {"id": "AppLab", "event": "schedule", "result": "success",
                 "run_url": "https://github.com/riccardopinato/AppLab/actions/runs/401"}
        second = {"id": "AppLab", "event": "push", "result": "success",
                  "run_url": "https://github.com/riccardopinato/AppLab/actions/runs/402"}
        got = reconcile(self.data, [first, second], "2026-11-11T17:30:00Z")
        for entry in got["history"]:
            if entry["event"] == "schedule":
                entry["run_url"] = "https://github.com/riccardopinato/other/actions/runs/401"
                entry["after"]["last_snapshot_run"] = entry["run_url"]
            entry["before"]["last_snapshot_run"] = "https://github.com/riccardopinato/other/actions/runs/401"
        with self.assertRaises(ValueError):
            validate(got)

    def test_no_cross_repo_urls(self):
        d = copy.deepcopy(self.data)
        row = next(x for x in d["repositories"] if x["id"] == "AppLab")
        row["evidence_url"] = "https://github.com/other/other/actions"
        with self.assertRaises(ValueError):
            validate(d)


if __name__ == "__main__":
    unittest.main()
