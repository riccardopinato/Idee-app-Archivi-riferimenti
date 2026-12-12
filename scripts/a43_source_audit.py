#!/usr/bin/env python3
"""A4.3 complete conservative coverage gate (207 CAP/app pairs in 3 apps).

Screening a pinned source tree does NOT certify absence. Even source + exact
Flutter CI proves only the explicitly bounded scope and no physical Android,
native runtime, Play store, licence, provider or owner product approval.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1] / "12-CAPABILITY-E-IMPLEMENTAZIONI"
APP_HEADS = {
    "Agenda-per-Anna": ("4194babc9aa0d331ec7d09fb2f178764d6871b78",
        "https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/48316381340"),
    "Notes-Ecosistema": ("e14627db10199a40c9c15d50df84cb4f1277cace",
        "https://github.com/riccardopinato/Notes-Ecosistema/actions/runs/48748263612"),
}
GRADES = {"SCOPED_CODE_AND_CI", "PARTIAL_SCOPE_AND_CI",
          "ADJACENT_NOT_CAP", "NO_DIRECT_EVIDENCE"}
ACTION = {
    "SCOPED_CODE_AND_CI": "PRESERVE_AND_REUSE_VERIFIED_SCOPE",
    "PARTIAL_SCOPE_AND_CI": "EXTEND_EXISTING_ONLY_WHEN_APPROVED",
    "ADJACENT_NOT_CAP": "DO_NOT_ASSERT_IMPLEMENTED",
    "NO_DIRECT_EVIDENCE": "FOLLOWUP_SOURCE_UI_PROVIDER_INVESTIGATION",
}
PATH = re.compile(r"^(?!/)(?!.*(?:^|/)\.\.?/)[A-Za-z0-9_./-]+\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")


def load(path):
    return json.loads((BASE / path).read_text(encoding="utf-8"))


def audit(catalogue, inventory, a4, a42, anna, notes):
    if any(v.get("schema_version") != 1
           for v in (catalogue, inventory, a4, a42, anna, notes)):
        raise ValueError("Unexpected schema")
    if len(catalogue["records"]) != 199:
        raise ValueError("CAP baseline drift")
    heads = {x["name"]: x for x in inventory["repositories"]}
    old_ids = set()
    for item in a4["findings"]:
        if item.get("cap_id") and item["registry_state"] != "NOT_ASSOCIATED":
            key = (item["repository"].split("/")[-1], item["cap_id"])
            if key in old_ids:
                raise ValueError("Duplicate A4 association")
            old_ids.add(key)
    for item in a42["findings"]:
        key = (item["app"], item["cap_id"])
        if key in old_ids:
            raise ValueError("Duplicate A4/A4.2 association")
        old_ids.add(key)
    if len(old_ids) != 75:
        raise ValueError("Unexpected previous 75 A4/A4.2 mapped cases")
    caps = {cap["id"]: cap for cap in catalogue["records"]}
    if len(caps) != 199:
        raise ValueError("Duplicate CAP IDs")
    new = {}
    for batch in (anna, notes):
        name = batch.get("app")
        if name not in APP_HEADS:
            raise ValueError("Unexpected A4.3 repository")
        source_sha, run = APP_HEADS[name]
        inv = heads.get(name)
        if (batch.get("head_sha") != source_sha
                or inv is None or inv.get("head_sha") != source_sha
                or batch.get("authority") !=
                   "PINNED_MAIN_SCOPED_SOURCE_AND_TEST_SCREEN_NO_DEVICE_NO_COMPLETE_CAP_CLAIM"):
            raise ValueError("Stale/misrepresented A4.3 source HEAD")
        if len(batch["records"]) != batch["screened_associations"]:
            raise ValueError("Dropped A4.3 records")
        for record in batch["records"]:
            key = (name, record["id"])
            if key in old_ids or key in new:
                raise ValueError("Duplicate A4/A4.2/A4.3 case")
            grade = record["grade"]
            if grade not in GRADES:
                raise ValueError("Unknown evidence grade")
            cap = caps.get(record["id"])
            if (not cap or cap["app_states"].get(name) != record["state"]
                    or record.get("canonical_state_unchanged") != record["state"]):
                raise ValueError("Historical CAP status changed")
            if (record["source_head_sha"] != source_sha
                    or record["ci_run_url"] != run
                    or not SHA.fullmatch(record["source_head_sha"])):
                raise ValueError("Broken source/CI pin")
            src, test = record.get("source_path"), record.get("test_path")
            if grade == "NO_DIRECT_EVIDENCE":
                if src is not None or test is not None:
                    raise ValueError("Unproven path treated as evidence")
            elif not (isinstance(src, str) and PATH.fullmatch(src)
                      and isinstance(test, str) and PATH.fullmatch(test)):
                raise ValueError("Missing or unsafe source/test path")
            if not all(isinstance(record.get(k), str) and record[k].strip()
                       for k in ("observed_boundary", "remaining_gate")):
                raise ValueError("Missing bounded scope/gate")
            if grade == "NO_DIRECT_EVIDENCE" and "Non dedurre" not in record["remaining_gate"] \
                    and "Non certificare assenza" not in record["remaining_gate"]:
                raise ValueError("Unverified does not mean absent")
            new[key] = record
    if len(new) != 132:
        raise ValueError("A4.3 must cover all 132 residual CAP/app pairs")
    by_grade = Counter(x["grade"] for x in new.values())
    if by_grade != Counter({"SCOPED_CODE_AND_CI": 32, "PARTIAL_SCOPE_AND_CI": 10,
                            "ADJACENT_NOT_CAP": 57, "NO_DIRECT_EVIDENCE": 33}):
        raise ValueError("A4.3 grade counts changed without audit")
    cap_associations = [(name, cap["id"], status)
                        for cap in catalogue["records"]
                        for name, status in cap["app_states"].items()
                        if name in {"Agenda-per-Anna", "Android-Omni-Cleaner", "Notes-Ecosistema"}]
    expected = {(name, cap_id) for name, cap_id, _ in cap_associations}
    covered = old_ids | set(new)
    if len(cap_associations) != 207 or covered != expected:
        raise ValueError("A4 + A4.2 + A4.3 coverage is incomplete or contains phantom CAPs")

    out_rows = []
    for app, cap_id, state in cap_associations:
        case = new.get((app, cap_id))
        if case is None:
            out_rows.append({
                "app": app, "cap_id": cap_id, "canonical_state": state,
                "review_wave": "A4_OR_A42", "finding": "PRESERVE_PREVIOUS_SCOPED_EVIDENCE",
                "safe_action": "USE_PREVIOUS_EVIDENCE_AND_SCOPE",
            })
        else:
            out_rows.append({
                "app": app, "cap_id": cap_id, "canonical_state": state,
                "review_wave": "A4.3", "finding": case["grade"],
                "safe_action": ACTION[case["grade"]],
                "source_head_sha": case["source_head_sha"],
            })
    return {
        "schema_version": 1,
        "authority": "A43_DERIVED_DECISION_FILTER_NO_PRODUCT_APPROVAL_NO_CAP_PROMOTION",
        "source_heads": {k: v[0] for k, v in APP_HEADS.items()},
        "counts": {
            "cap_records": 199,
            "canonical_all_app_associations": sum(len(x["app_states"]) for x in catalogue["records"]),
            "scoped_three_app_associations": 207,
            "previous_A4_A42_reviewed": len(old_ids),
            "wave_A43_reviewed": len(new),
            "all_reviewed": len(covered),
            "historical_status_changes": 0,
            "new_proposals_approved": 0,
            "physical_device_passes_claimed": 0,
            "grades": dict(sorted(by_grade.items())),
            "by_app": dict(sorted(Counter(a for a, _ in new).items())),
            "new_proposals": sum(record["state"] == "PROPOSTA" for record in new.values()),
            "new_historical": sum(record["state"] != "PROPOSTA" for record in new.values()),
        },
        "rows": sorted(out_rows, key=lambda x: (x["app"], x["cap_id"])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Optional derived report; never canonical")
    args = parser.parse_args()
    result = audit(load("REGISTRO_CAPABILITY.json"), load("SOURCE_INVENTORY.json"),
                   load("A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json"),
                   load("A42_PROPOSAL_SOURCE_EVIDENCE_2026-12-11.json"),
                   load("A43_ANNA_REMAINING_2026-12-11.json"),
                   load("A43_NOTES_REMAINING_2026-12-11.json"))
    print(json.dumps(result["counts"], ensure_ascii=False, sort_keys=True))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8")


if __name__ == "__main__":
    main()
