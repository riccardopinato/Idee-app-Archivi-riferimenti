#!/usr/bin/env python3
"""Read-only, three-axis triage of canonical CAP/app associations.

This emits evidence gaps; it never changes product decisions, CAP state,
completion claims or consumer app files. A historical CI proof is not an
exact-current-HEAD test unless the separately pinned sources match.
"""
import argparse
import json
from pathlib import Path
import re
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "12-CAPABILITY-E-IMPLEMENTAZIONI"
STATES = {"PROPOSTA", "ROADMAP_STORICA", "SOURCE_REPORTED", "DONOR_REPORTED",
          "SOURCE_CONFIRMED", "CI_VERIFIED", "DEVICE_VERIFIED", "RELEASE", "BLOCKED"}
PRODUCT = {"DA_VALUTARE", "APPROVATA", "IN_ROADMAP", "RINVIATA", "SCARTATA", "FUORI_SCOPE"}
COMPLETION = {"NON_IMPLEMENTATA", "PARZIALE", "COMPLETA_PER_SCOPE",
              "DA_VERIFICARE", "REGRESSIONE", "NON_APPLICABILE"}
SHA = re.compile(r"^[0-9a-f]{40}$")


def reconcile(registry, inventory):
    if registry.get("schema_version") != 1 or inventory.get("schema_version") != 1:
        raise ValueError("Invalid catalog/inventory schema")
    records, repo_rows = registry.get("records"), inventory.get("repositories")
    if not isinstance(records, list) or not isinstance(repo_rows, list):
        raise ValueError("Invalid records or repositories")
    if len({r["id"] for r in records}) != len(records):
        raise ValueError("Duplicate CAP IDs")
    if len({r["name"] for r in repo_rows}) != len(repo_rows):
        raise ValueError("Duplicate repository inventory")
    heads = {r["name"]: r for r in repo_rows}
    rows = []
    for cap in records:
        if not re.fullmatch(r"CAP-[0-9]{4}", cap["id"]):
            raise ValueError("Invalid CAP ID")
        states = cap.get("app_states", {})
        if not states:
            raise ValueError("CAP without consumers")
        if set(states) != set(cap.get("integration_ease_percent", {})):
            raise ValueError("Missing or orphan ease estimate")
        decisions = cap.get("app_product_decisions", {})
        completions = cap.get("app_scope_completion", {})
        if set(decisions) - set(states) or set(completions) - set(states):
            raise ValueError("Orphan product decision/completion")
        for app, status in states.items():
            if status not in STATES:
                raise ValueError("Unknown evidence stage " + status)
            explicit_decision = decisions.get(app)
            explicit_completion = completions.get(app)
            if explicit_decision is not None:
                if not isinstance(explicit_decision, dict):
                    raise ValueError("Product decision must be an object")
                decision = explicit_decision.get("decision")
                if decision not in PRODUCT or (
                        decision != "DA_VALUTARE"
                        and not explicit_decision.get("evidence_ref")):
                    raise ValueError("Product decision requires explicit evidence")
            if explicit_completion is not None and (
                    not isinstance(explicit_completion, dict)
                    or explicit_completion.get("state") not in COMPLETION
                    or not explicit_completion.get("scope")
                    or not explicit_completion.get("evidence_ref")):
                raise ValueError("Completion requires scope and evidence")
            evidence = cap.get("implementation_evidence", {}).get(app) or {}
            partial = cap.get("partial_source_evidence_v28", {}).get(app) or {}
            historical_audit = (cap.get("anna_full_source_audit") or {}) if app == "Agenda-per-Anna" else {}
            source_sha = evidence.get("source_sha")
            # CAP app keys are historical product names, not guaranteed GitHub repo names.
            observed = heads.get(app)
            observed_sha = (observed or {}).get("head_sha")
            accessible = bool(observed and str(observed.get("access_status", "")).startswith(
                "ACCESSIBLE_"))
            direct_proof = bool(
                source_sha and SHA.fullmatch(source_sha)
                and evidence.get("source_path") and evidence.get("test_path")
                and evidence.get("source_state") == "MERGED"
                and evidence.get("merged_pr") and evidence.get("ci_check_url"))
            historical_proof = bool(historical_audit.get("evidence") and
                                    historical_audit.get("target_sha"))
            source_is_current = bool(direct_proof and accessible and
                                     source_sha == observed_sha)
            if explicit_completion:
                completion = explicit_completion["state"]
                completion_basis = "EXPLICIT_PINNED_SCOPE"
            elif partial.get("full_capability_complete") is False:
                completion = "PARZIALE"
                completion_basis = "RECORDED_PARTIAL_SOURCE_EVIDENCE"
            else:
                completion = "DA_VERIFICARE"
                completion_basis = "NO_EXPLICIT_CURRENT_COMPLETION_PROOF"
            gaps = []
            if not explicit_decision:
                gaps.append("PRODUCT_DECISION_NOT_DOCUMENTED")
            if status == "CI_VERIFIED" and not direct_proof:
                gaps.append("CI_WITHOUT_STRUCTURED_IMPLEMENTATION_EVIDENCE")
            if direct_proof and not source_is_current:
                gaps.append("HISTORICAL_CI_SOURCE_NOT_CURRENT_HEAD")
            if partial.get("full_capability_complete") is False:
                gaps.append("FUNCTIONAL_DELTA_REMAINS")
            if not observed:
                gaps.append("APP_NAME_REPOSITORY_MAPPING_NOT_ESTABLISHED")
            elif not accessible:
                gaps.append("REPO_NOT_ACCESSIBLE_IN_CURRENT_SNAPSHOT")
            if status in {"SOURCE_REPORTED", "DONOR_REPORTED", "ROADMAP_STORICA"}:
                gaps.append("FRESH_SOURCE_OR_RUNTIME_VERIFICATION_NEEDED")
            if historical_proof and not direct_proof:
                gaps.append("HISTORICAL_AUDIT_ONLY_NO_STRUCTURED_PASS")
            rows.append({
                "cap_id": cap["id"], "title": cap["title"], "app": app,
                "evidence_state": status,
                "product_decision": explicit_decision["decision"] if explicit_decision
                                    else "NOT_DOCUMENTED",
                "completion": completion, "completion_basis": completion_basis,
                "source_head_sha": observed_sha, "source_head_observed": accessible,
                "historical_structured_ci": direct_proof,
                "structured_ci_on_observed_head": source_is_current,
                "remaining_gates": gaps,
                "next_gate": cap["next_gate"],
            })
    if len(rows) != sum(len(c["app_states"]) for c in records):
        raise ValueError("Association loss")
    statuses = Counter(x["evidence_state"] for x in rows)
    comp = Counter(x["completion"] for x in rows)
    return {
        "schema_version": 1, "authority": "DERIVED_AUDIT_ONLY",
        "catalog_updated_at": registry.get("updated_at"),
        "inventory_updated_at": inventory.get("updated_at"),
        "source_sha_currentness": "EXACT_ONLY_NOT_DEVICE_OR_RELEASE",
        "counts": {"caps": len(records), "apps": len({x["app"] for x in rows}),
                   "associations": len(rows),
                   "with_structured_historical_ci": sum(x["historical_structured_ci"] for x in rows),
                   "ci_on_observed_source_head": sum(x["structured_ci_on_observed_head"] for x in rows),
                   "explicit_product_decisions": sum(x["product_decision"] not in {"NOT_DOCUMENTED", "DA_VALUTARE"} for x in rows),
                   "by_evidence_state": dict(sorted(statuses.items())),
                   "by_completion": dict(sorted(comp.items()))},
        "associations": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="Optional output artifact, never canonical")
    args = parser.parse_args()
    result = reconcile(json.loads((BASE / "REGISTRO_CAPABILITY.json").read_text(encoding="utf-8")),
                       json.loads((BASE / "SOURCE_INVENTORY.json").read_text(encoding="utf-8")))
    print(json.dumps(result["counts"], ensure_ascii=False, sort_keys=True))
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                             encoding="utf-8")


if __name__ == "__main__":
    main()
