#!/usr/bin/env python3
"""A4.2 conservative merge of two immutable source-evidence overlays.

This script neither upgrades canonical CAP app_states nor asserts complete feature,
product approval, signed artifact, physical device, provider, or Store truth.
"""
from collections import Counter
import json
from pathlib import Path
import re
import argparse

BASE = Path(__file__).resolve().parents[1] / "12-CAPABILITY-E-IMPLEMENTAZIONI"
A4 = "A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json"
A42 = "A42_PROPOSAL_SOURCE_EVIDENCE_2026-12-11.json"
GRADES = {"SCOPED_IMPLEMENTATION", "PARTIAL_IMPLEMENTATION", "ADJACENT_NOT_EQUIVALENT"}
SHA = re.compile(r"[0-9a-f]{40}\Z")
URL = re.compile(r"https://github[.]com/riccardopinato/([A-Za-z0-9._-]+)/actions/runs/[0-9]+\Z")
SOURCE = re.compile(r"(?!/)(?!.*(?:^|/)\.\.?/)[A-Za-z0-9_./-]+\Z")
A42_ACTION = {
    "SCOPED_IMPLEMENTATION": "NO_DUPLICATE_BUILD_FOR_PROVEN_SCOPE",
    "PARTIAL_IMPLEMENTATION": "EXTEND_EXISTING_ONLY_AFTER_PRODUCT_DECISION",
    "ADJACENT_NOT_EQUIVALENT": "DO_NOT_CLAIM_CAP_IMPLEMENTED",
}


def reconcile(catalogue, inventory, a4, wave):
    if (catalogue.get("schema_version") != 1
            or inventory.get("schema_version") != 1
            or a4.get("schema_version") != 1 or wave.get("schema_version") != 1
            or wave.get("authority") !=
                "PINNED_MAIN_SCOPED_SOURCE_TEST_CI_NO_DEVICE_NO_STORE"):
        raise ValueError("Invalid A4.2 authority/schema")
    if len(catalogue["records"]) != 199:
        raise ValueError("Unexpected CAP baseline; reconcile before update")
    caps = {c["id"]: c for c in catalogue["records"]}
    repo_heads = {r["name"]: r["head_sha"] for r in inventory["repositories"]}
    expected_source = {
        "Agenda-per-Anna": ("4194babc9aa0d331ec7d09fb2f178764d6871b78",
            "https://github.com/riccardopinato/Agenda-per-Anna/actions/runs/48316381340"),
        "Notes-Ecosistema": ("e14627db10199a40c9c15d50df84cb4f1277cace",
            "https://github.com/riccardopinato/Notes-Ecosistema/actions/runs/48748263612"),
    }
    note_proof = wave.get("notes_ci", {})
    if not (note_proof.get("source_sha") == expected_source["Notes-Ecosistema"][0]
            and note_proof.get("run_url") == expected_source["Notes-Ecosistema"][1]
            and note_proof.get("conclusion") == "SUCCESS"
            and note_proof.get("app_source_changed") is False
            and note_proof.get("qa_pr_closed_without_merge") is True
            and SHA.fullmatch(note_proof.get("qa_workflow_head_sha", ""))
            and note_proof["qa_workflow_head_sha"] != note_proof["source_sha"]
            and note_proof.get("steps") == [
                "assert_checkout_sha SUCCESS",
                "pub_get_enforce_lockfile SUCCESS",
                "flutter_analyze_no_pub SUCCESS",
                "flutter_test_full_suite_no_pub SUCCESS",
            ]):
        raise ValueError("Notes Flutter proof is not exact/complete")
    prior = {(f["repository"].split("/", 1)[1], f["cap_id"]): f
             for f in a4["findings"] if f.get("cap_id")
             and f["registry_state"] != "NOT_ASSOCIATED"}
    if len(prior) != 24:
        raise ValueError("Predecessor mapping changed")
    new, ids = {}, set()
    for f in wave["findings"]:
        cap_id, repo = f.get("cap_id"), f.get("repository", "")
        name = repo.split("/", 1)[-1]
        grade = f.get("grade")
        if not (re.fullmatch(r"A42-[0-9]{3}", f.get("id", ""))
                and f["id"] not in ids and name in expected_source
                and repo == "riccardopinato/" + name and grade in GRADES):
            raise ValueError("Invalid A4.2 case identity")
        ids.add(f["id"])
        if not (cap_id in caps
                and cap_id in caps and caps[cap_id]["app_states"].get(name) == "PROPOSTA"
                and f.get("registry_state") == "PROPOSTA"):
            raise ValueError("A4.2 case was not a historical PROPOSTA")
        if (name, cap_id) in prior or (name, cap_id) in new:
            raise ValueError("Duplicate A4/A4.2 case")
        source_sha, run = expected_source[name]
        if (f.get("source_head_sha") != source_sha
                or repo_heads.get(name) != source_sha
                or f.get("ci_run_url") != run
                or not SHA.fullmatch(source_sha)
                or not URL.fullmatch(run)):
            raise ValueError("Source HEAD/CI mismatch")
        if not all(isinstance(f.get(k), str) and f[k].strip()
                   for k in ("implemented_scope", "remaining_delta")):
            raise ValueError("Missing functional delta")
        if (not f.get("source_paths") or not f.get("test_paths")
                or not all(isinstance(p, str) and SOURCE.fullmatch(p)
                           for p in f["source_paths"] + f["test_paths"])):
            raise ValueError("Source/test file evidence required")
        if not (len(set(f["source_paths"])) == len(f["source_paths"])
                and len(set(f["test_paths"])) == len(f["test_paths"])):
            raise ValueError("Duplicate evidence files")
        new[(name, cap_id)] = f

    all_associations = [(name, c["id"], status)
                        for c in catalogue["records"]
                        for name, status in c["app_states"].items()
                        if name in {"Agenda-per-Anna", "Android-Omni-Cleaner", "Notes-Ecosistema"}]
    if len(all_associations) != 207:
        raise ValueError("Unexpected three-app CAP cardinality")
    by_grade = Counter(x["grade"] for x in new.values())
    if not (len(new) == 51 and by_grade == Counter({
            "SCOPED_IMPLEMENTATION": 8, "PARTIAL_IMPLEMENTATION": 24,
            "ADJACENT_NOT_EQUIVALENT": 19})):
        raise ValueError("Wave count drift; avoid silent reclassification")

    rows = []
    for app, cap, status in all_associations:
        old, item = prior.get((app, cap)), new.get((app, cap))
        if old is not None:
            action, proof, grade = old["action"], "A4", old["grade"]
        elif item is not None:
            action, proof, grade = A42_ACTION[item["grade"]], "A4.2", item["grade"]
        else:
            action, proof, grade = "VERIFY_BEFORE_PROPOSAL", None, "NOT_AUDITED"
        rows.append({"app": app, "cap_id": cap,
                     "canonical_evidence_state_unchanged": status,
                     "audited_in": proof, "source_scope": grade,
                     "safe_action": action,
                     "evidence_id": (old or item or {}).get("id")})

    return {
        "schema_version": 1, "authority": "A4_A42_DERIVED_QUEUE_NO_CANONICAL_PROMOTION",
        "counts": {
            "registered_capabilities": len(caps),
            "all_catalogue_associations_three_apps": len(rows),
            "previously_scoped_A4": len(prior),
            "new_proposals_triaged_A42": len(new),
            "new_real_scoped_or_partial_subfeatures": by_grade["SCOPED_IMPLEMENTATION"]
                                                      + by_grade["PARTIAL_IMPLEMENTATION"],
            "new_adjacent_not_equivalent": by_grade["ADJACENT_NOT_EQUIVALENT"],
            "all_scoped_A4_A42": len(prior) + len(new),
            "not_audited_yet": len(rows) - len(prior) - len(new),
            "proposal_states_changed": 0,
            "app_code_modified": 0,
            "device_or_play_pass_claimed": 0,
        },
        "rows": sorted(rows, key=lambda x: (x["app"], x["cap_id"])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Optional derived report; never canonical")
    args = parser.parse_args()
    def read(name):
        return json.loads((BASE / name).read_text(encoding="utf-8"))
    report = reconcile(read("REGISTRO_CAPABILITY.json"),
                       read("SOURCE_INVENTORY.json"), read(A4), read(A42))
    print(json.dumps(report["counts"], ensure_ascii=False, sort_keys=True))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8")


if __name__ == "__main__":
    main()
