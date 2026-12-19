#!/usr/bin/env python3
"""Deterministic verification, provenance, and consistency auditor for Indian Institutions."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RESEARCH_DIR = Path(__file__).resolve().parent
ROOT = RESEARCH_DIR.parent
DATA_DIR = ROOT / "data"
INST_DIR = DATA_DIR / "institutions"
SOURCES_DIR = RESEARCH_DIR / "sources"
TRACKER_PATH = RESEARCH_DIR / "tracker.json"

sys.path.insert(0, str(ROOT))
import build as book_build  # noqa: E402

REQUIRED_CLAIM_KEYS = {
    "legal_basis_and_amendments",
    "nodal_ministry_and_hq",
    "composition_and_eligibility",
    "selection_and_appointment",
    "tenure_age_and_reappointment",
    "removal_and_salary",
    "mandate_exclusions_and_appeals",
    "genesis_and_landmark_cases",
}

VALID_CLAIM_STATUSES = {"VERIFIED", "CORRECTED", "FLAGGED"}
VALID_OVERALL_STATUSES = {"VERIFIED", "FLAGGED", "DRAFT"}

BANNED_TEXT_PATTERNS = [
    re.compile(r"\bTODO\b", re.IGNORECASE),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bPILOT BUILD\b", re.IGNORECASE),
    re.compile(r"\bFIXME\b", re.IGNORECASE),
    re.compile(r"\bplaceholder\b", re.IGNORECASE),
    re.compile(r"\bcheck\s+post[- ]\d{4}\b", re.IGNORECASE),
    re.compile(r"\bto\s+be\s+(?:confirmed|verified|checked)\b", re.IGNORECASE),
    re.compile(r"\bverify\s+later\b", re.IGNORECASE),
]

BATCH_BY_PART = {
    1: "Batch 1 (Part I)",
    2: "Batch 2 (Part II)",
    3: "Batch 4 (Part III)",
    4: "Batch 5 (Part IV)",
    5: "Batch 3 (Part V - High-Yield Sprint)",
    6: "Batch 6 (Part VI)",
    7: "Batch 7 (Part VII)",
}


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def scan_text_fields(obj: object, prefix: str = "") -> list[tuple[str, str]]:
    hits: list[tuple[str, str]] = []
    if isinstance(obj, str):
        for pat in BANNED_TEXT_PATTERNS:
            if pat.search(obj):
                hits.append((prefix, pat.pattern))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            hits.extend(scan_text_fields(v, f"{prefix}.{k}" if prefix else k))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            hits.extend(scan_text_fields(item, f"{prefix}[{idx}]"))
    return hits


def validate_source_sidecar(inst: dict, source_path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    flags: list[str] = []
    if not source_path.exists():
        errors.append(f"Missing provenance sidecar: {source_path.relative_to(ROOT)}")
        return errors, flags

    src = load_json(source_path)
    if src.get("id") != inst["id"] or src.get("order") != inst["order"] or src.get("part") != inst["part"]:
        errors.append(
            f"{source_path.name}: identity mismatch with institution ({src.get('id')}/#{src.get('order')} vs {inst['id']}/#{inst['order']})"
        )

    overall = src.get("overall_status")
    if overall not in VALID_OVERALL_STATUSES:
        errors.append(f"{source_path.name}: invalid overall_status {overall!r}")
    elif overall == "DRAFT":
        errors.append(f"{source_path.name}: overall_status is still DRAFT")

    claims = src.get("claims")
    if not isinstance(claims, dict):
        errors.append(f"{source_path.name}: 'claims' must be an object")
        return errors, flags

    missing_claims = sorted(REQUIRED_CLAIM_KEYS - set(claims.keys()))
    if missing_claims:
        errors.append(f"{source_path.name}: missing claim blocks {missing_claims}")

    for key, claim in claims.items():
        if not isinstance(claim, dict):
            errors.append(f"{source_path.name}: claim {key!r} must be an object")
            continue
        status = claim.get("status")
        if status not in VALID_CLAIM_STATUSES:
            errors.append(f"{source_path.name}: claim {key!r} invalid status {status!r}")
        if not str(claim.get("citation", "")).strip():
            errors.append(f"{source_path.name}: claim {key!r} missing legal citation")
        urls = claim.get("sources")
        if not isinstance(urls, list) or not any(isinstance(u, str) and u.startswith("http") for u in urls):
            errors.append(f"{source_path.name}: claim {key!r} needs at least one http(s) source URL")
        if status == "FLAGGED":
            flags.append(f"#{inst['order']:03d} {inst['acronym']} [{key}]: {claim.get('notes', 'flagged')}")

    for flag in src.get("unresolved_flags", []):
        flags.append(f"#{inst['order']:03d} {inst['acronym']} [unresolved]: {flag}")

    return errors, flags


def sync_tracker(roster: dict) -> dict:
    existing = {}
    if TRACKER_PATH.exists():
        old = load_json(TRACKER_PATH)
        existing = {item["id"]: item for item in old.get("entries", [])}

    inst_by_id = {}
    for p in sorted(INST_DIR.glob("*.json")):
        rec = load_json(p)
        inst_by_id[rec["id"]] = (p, rec)

    entries = []
    counts = {"total": 0, "researched": 0, "verified": 0, "flagged": 0, "pending": 0}
    for part in roster["parts"]:
        pno = part["part_number"]
        for entry in part["entries"]:
            counts["total"] += 1
            eid = entry["id"]
            order = entry["order"]
            slug_file = f"{order:03d}_{eid.split('-')[0]}"  # fallback hint only
            inst_pair = inst_by_id.get(eid)
            prev = existing.get(eid, {})

            inst_rel = str(inst_pair[0].relative_to(ROOT)) if inst_pair else None
            src_path = SOURCES_DIR / f"{inst_pair[0].stem}.sources.json" if inst_pair else None
            src_rel = str(src_path.relative_to(ROOT)) if (src_path and src_path.exists()) else None

            status = "pending"
            flag_count = 0
            last_verified = prev.get("last_verified")
            if inst_pair:
                status = "researched"
                if src_path and src_path.exists():
                    src_data = load_json(src_path)
                    overall = src_data.get("overall_status", "DRAFT")
                    flag_count = len(src_data.get("unresolved_flags", [])) + sum(
                        1
                        for c in src_data.get("claims", {}).values()
                        if isinstance(c, dict) and c.get("status") == "FLAGGED"
                    )
                    last_verified = src_data.get("last_verified", last_verified)
                    if overall == "VERIFIED" and flag_count == 0:
                        status = "verified"
                    elif overall == "FLAGGED" or flag_count > 0:
                        status = "flagged"

            counts[status] += 1
            entries.append(
                {
                    "order": order,
                    "part": pno,
                    "batch": BATCH_BY_PART[pno],
                    "id": eid,
                    "name": entry["name"],
                    "acronym": entry["acronym"],
                    "roster_status": entry["status"],
                    "status": status,
                    "institution_file": inst_rel,
                    "sources_file": src_rel,
                    "flag_count": flag_count,
                    "last_verified": last_verified,
                }
            )

    tracker = {
        "summary": counts,
        "entries": entries,
    }
    TRACKER_PATH.parent.mkdir(parents=True, exist_ok=True)
    with TRACKER_PATH.open("w", encoding="utf-8") as fh:
        json.dump(tracker, fh, indent=2, ensure_ascii=False)
    return tracker


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Indian Institutions data & provenance")
    parser.add_argument("--part", type=int, choices=range(1, 8), help="Restrict audit to Part 1..7")
    parser.add_argument("--sync-tracker", action="store_true", help="Write/refresh research/tracker.json")
    parser.add_argument("--strict-flags", action="store_true", help="Exit non-zero if any FLAGGED items exist")
    args = parser.parse_args()

    roster = load_json(DATA_DIR / "roster.json")
    roster_by_id = {}
    roster_orders = set()
    for part in roster["parts"]:
        for entry in part["entries"]:
            roster_by_id[entry["id"]] = (part["part_number"], entry)
            roster_orders.add(entry["order"])

    inst_files = sorted(INST_DIR.glob("*.json"))
    seen_ids: set[str] = set()
    seen_orders: set[int] = set()
    errors: list[str] = []
    flags: list[str] = []
    audited_count = 0

    for path in inst_files:
        rec = load_json(path)
        if args.part and rec.get("part") != args.part:
            continue
        audited_count += 1

        errors.extend(book_build.validate_institution(rec, path))

        rid = rec.get("id")
        rorder = rec.get("order")
        if rid in seen_ids:
            errors.append(f"{path.name}: duplicate id {rid!r}")
        seen_ids.add(rid)
        if rorder in seen_orders:
            errors.append(f"{path.name}: duplicate order {rorder!r}")
        seen_orders.add(rorder)

        if rid not in roster_by_id:
            errors.append(f"{path.name}: id {rid!r} not found in data/roster.json")
        else:
            expected_part, r_entry = roster_by_id[rid]
            if rec.get("part") != expected_part or rorder != r_entry["order"]:
                errors.append(
                    f"{path.name}: part/order ({rec.get('part')}/#{rorder}) mismatches roster ({expected_part}/#{r_entry['order']})"
                )

        for field_path, pat in scan_text_fields(rec):
            errors.append(f"{path.name}: banned text pattern {pat!r} at {field_path}")

        src_path = SOURCES_DIR / f"{path.stem}.sources.json"
        src_errs, src_flags = validate_source_sidecar(rec, src_path)
        errors.extend(src_errs)
        flags.extend(src_flags)

    if args.sync_tracker:
        tracker = sync_tracker(roster)
        print(f"Synced tracker.json: {tracker['summary']}")

    print(f"Audited {audited_count} institution record(s) (of {len(roster_orders)} in master roster).")
    if flags:
        print(f"\nFLAGGED ITEMS ({len(flags)}):")
        for f in flags:
            print(f"  [FLAG] {f}")

    if errors:
        print(f"\nAUDIT ERRORS ({len(errors)}):", file=sys.stderr)
        for e in errors:
            print(f"  [ERR] {e}", file=sys.stderr)
        return 1

    if args.strict_flags and flags:
        return 2

    print("Audit passed with 0 structural/provenance errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
