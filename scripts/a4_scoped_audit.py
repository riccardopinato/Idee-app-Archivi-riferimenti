#!/usr/bin/env python3
"""A4 audit gate: distinguish a scoped existing implementation from an unverified backlog.

Read-only. Canonical statuses, CAP IDs, product decisions and app files are never
mutated by this tool. App sources were read from immutable GitHub tree SHAs;
the local source inventory must preserve those exact identities.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"
AUDIT = BASE / "A4_SCOPED_SOURCE_EVIDENCE_2026-12-10.json"
SHA = re.compile(r"^[0-9a-f]{40}$")
CI_URL = re.compile(r"^https://github\.com/riccardopinato/([A-Za-z0-9._-]+)/actions/runs/[0-9]+$")
COVERED = {"SCOPED_CI", "PARTIAL_CI", "SCOPED_SOURCE", "PARTIAL_SOURCE"}
ALLOWED = COVERED | {"UNMERGED_PR", "NOT_VERIFIED"}
ACTIONS = {
    "SCOPED_CI": "DO_NOT_REIMPLEMENT_SCOPE",
    "PARTIAL_CI": "EXTEND_EXISTING_ONLY",
    "SCOPED_SOURCE": "DO_NOT_REIMPLEMENT_SCOPE",
    "PARTIAL_SOURCE": "EXTEND_EXISTING_ONLY",
    "UNMERGED_PR": "DO_NOT_COUNT_AS_MAIN",
    "NOT_VERIFIED": "AUDIT_BEFORE_PROPOSAL",
}


def safe_path(path):
    return (isinstance(path, str) and path and not path.startswith("/")
            and all(part not in ("", ".", "..") for part in path.split("/")))



def pinned_historical_inventory_head(name, historical_sha, source):
    """Allow a later immutable A6 snapshot without rewriting A4 historical evidence.

    The current inventory head can advance only when its explicit A6 review
    points back to the A4 SHA *and* to the immutable A6 source ledger. Mutating
    the current head without amending the A6 ledger still fails closed.
    """
    if source is None:
        return False
    if source.get("head_sha") == historical_sha:
        return True
    if name not in ("ArtDrift-Infinite-Art-Gallery", "GalleryDrift"):
        return False
    review = source.get("a6_review")
    if not isinstance(review, dict):
        return False
    evidence_file = BASE / "A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json"
    if not evidence_file.is_file():
        return False
    try:
        evidence = json.loads(evidence_file.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return False
    kind = "art" if name == "ArtDrift-Infinite-Art-Gallery" else "gallery"
    pinned = evidence.get("main", {}).get(kind, {})
    current = source.get("head_sha")
    return (
        SHA.fullmatch(str(current)) is not None
        and review.get("previous_inventory_sha") == historical_sha
        and review.get("head_sha") == current == pinned.get("sha")
        and review.get("evidence_path") ==
            "12-CAPABILITY-E-IMPLEMENTAZIONI/A6_ART_GALLERY_CROSS_AUDIT_2026-12-11.json"
        and review.get("ci_run_url") == pinned.get("ci_run")
        and review.get("ci_last_observed") == "PASS"
        and review.get("physical_device_not_verified") is True
    )


def analyze(registry, inventory, audit):
    if (registry.get("schema_version") != 1
            or inventory.get("schema_version") != 1
            or audit.get("schema_version") != 1
            or audit.get("authority") !=
               "PINNED_MAIN_SOURCE_AND_SCOPED_CI_ONLY_NO_DEVICE_OR_STORE"):
        raise ValueError("Invalid A4 authority or canonical schema")
    capmap = {cap["id"]: cap for cap in registry["records"]}
    if len(capmap) != len(registry["records"]):
        raise ValueError("Duplicate catalogue CAP")
    repo_by_name = {r["name"]: r for r in inventory["repositories"]}
    apps = audit["apps"]
    if len(apps) != 5 or len({a["repository"] for a in apps}) != 5:
        raise ValueError("A4 must cover five unique app repositories")
    appmap = {}
    for app in apps:
        repo, sha = app["repository"], app["head_sha"]
        if not (repo.startswith("riccardopinato/") and SHA.fullmatch(sha)):
            raise ValueError("Invalid A4 repository/commit")
        name = repo.split("/", 1)[1]
        source = repo_by_name.get(name)
        if not pinned_historical_inventory_head(name, sha, source):
            raise ValueError("Stale or unknown inventory HEAD for " + name)
        ci = app.get("ci_run_url")
        if ci is not None and (not CI_URL.fullmatch(ci)
                               or CI_URL.fullmatch(ci).group(1) != name):
            raise ValueError("Invalid CI source link")
        if (ci is None) != (app["ci_assertion"] == "NO_EXACT_HEAD_FLUTTER_SUITE_FOUND"):
            raise ValueError("Contradictory CI scope label")
        appmap[repo] = app

    findings, ids, mapping = audit["findings"], set(), {}
    for f in findings:
        fid, repo, grade = f["id"], f["repository"], f["grade"]
        if not re.fullmatch(r"A4-[0-9]{3}", fid) or fid in ids:
            raise ValueError("Duplicate or invalid A4 finding")
        ids.add(fid)
        app = appmap.get(repo)
        if not app or f["source_head_sha"] != app["head_sha"]:
            raise ValueError("Orphan/mismatched A4 source HEAD")
        if grade not in ALLOWED or f["action"] != ACTIONS[grade]:
            raise ValueError("Invalid A4 grade/action")
        if grade.endswith("_CI") and app["ci_run_url"] is None:
            raise ValueError("False exact HEAD CI")
        if grade.endswith("_SOURCE") and app["ci_run_url"] is not None:
            raise ValueError("Source-only grade contradicts CI-evidence lane")
        if not isinstance(f["existing_scope"], str) or not f["existing_scope"].strip():
            raise ValueError("Missing bounded scope")
        if not isinstance(f["remaining_gate"], str) or not f["remaining_gate"].strip():
            raise ValueError("Missing remaining gate")
        src, tests = f["source_paths"], f["test_paths"]
        if not isinstance(src, list) or not isinstance(tests, list):
            raise ValueError("Invalid source/test paths")
        if any(not safe_path(p) for p in src + tests):
            raise ValueError("Invalid relative source/test path")
        if grade in COVERED and (not src or not tests):
            raise ValueError("Uncited implementation/test claim")
        if grade in {"UNMERGED_PR", "NOT_VERIFIED"} and (src or tests):
            raise ValueError("Unverified/PR-only must not claim main source")
        if grade == "UNMERGED_PR":
            if not re.fullmatch(
                r"https://github\.com/riccardopinato/[A-Za-z0-9._-]+/pull/[0-9]+",
                f.get("pr_url", "")):
                raise ValueError("Missing unmerged PR proof")
        cap_id = f.get("cap_id")
        name = repo.split("/", 1)[1]
        if cap_id:
            if cap_id not in capmap:
                raise ValueError("Unknown CAP " + cap_id)
            expected = capmap[cap_id]["app_states"].get(name, "NOT_ASSOCIATED")
            if expected != f["registry_state"]:
                raise ValueError("Catalogue association state drift")
            if expected == "NOT_ASSOCIATED" and f.get("unmapped_crosswalk") is not True:
                raise ValueError("Unadmitted CAP/app crosswalk falsely mapped")
            if expected != "NOT_ASSOCIATED" and f.get("unmapped_crosswalk"):
                raise ValueError("Known association labeled unmapped")
            mapping[(name, cap_id)] = f
        elif f["registry_state"] != "NOT_CATALOGUED" or not f.get("external_key"):
            raise ValueError("Non-CAP scope requires external name")

    anna = {f["cap_id"]: f for f in findings if
            f["repository"].endswith("/Agenda-per-Anna") and
            f.get("cap_id") in {"CAP-0014", "CAP-0113"}}
    if set(anna) != {"CAP-0014", "CAP-0113"} or any(
            x["source_paths"] != ["lib/src/event_memory_capture.dart"]
            or x["equivalent_to"] not in anna
            for x in anna.values()):
        raise ValueError("Anna event-memory duplicate scope not reconciled")

    covered_apps = {"Agenda-per-Anna", "Android-Omni-Cleaner", "Notes-Ecosistema"}
    all_rows = [(name, cap["id"], state) for cap in registry["records"]
                for name, state in cap["app_states"].items() if name in covered_apps]
    if len(all_rows) != len(set((a, c) for a, c, _ in all_rows)):
        raise ValueError("Duplicate canonical CAP/app")
    result_rows = []
    for name, cap, status in all_rows:
        f = mapping.get((name, cap))
        result_rows.append({
            "app": name, "cap_id": cap, "catalogue_evidence_state": status,
            "a4_result": f["grade"] if f else "A4_NOT_YET_REVIEWED",
            "next_action": f["action"] if f else "VERIFY_BEFORE_NEW_BUILD",
            "a4_ref": f["id"] if f else None,
        })
    grade_counts = Counter(f["grade"] for f in findings)
    actionable = [f for f in findings if f["grade"] in COVERED]
    return {
        "authority": audit["authority"],
        "factory_baseline_sha": audit["factory_baseline_sha"],
        "audited_repos": len(appmap),
        "audited_scopes": len(findings),
        "source_test_scopes": len(actionable),
        "pr_only_or_unverified": len(findings) - len(actionable),
        "unmapped_crosswalks": sorted(
            f["repository"] + ":" + f["cap_id"]
            for f in findings if f.get("unmapped_crosswalk")),
        "grades": dict(sorted(grade_counts.items())),
        "mapped_catalogue_associations": len(all_rows),
        "a4_reviewed_catalogue_associations": sum(r["a4_ref"] is not None for r in result_rows),
        "catalogue_associations_pending_a4": sum(r["a4_ref"] is None for r in result_rows),
        "association_rows": sorted(result_rows, key=lambda x: (x["app"], x["cap_id"])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Optional derived report; never canonical")
    args = parser.parse_args()
    reg = json.loads((BASE / "REGISTRO_CAPABILITY.json").read_text(encoding="utf-8"))
    inv = json.loads((BASE / "SOURCE_INVENTORY.json").read_text(encoding="utf-8"))
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    result = analyze(reg, inv, audit)
    print(json.dumps({k: v for k, v in result.items() if k != "association_rows"},
                     sort_keys=True, ensure_ascii=False))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8")


if __name__ == "__main__":
    main()
