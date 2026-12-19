# Research & Credibility Verification Workspace

> **Isolation Rule**: Everything inside `research/` is strictly for source gathering, provenance tracking, adversarial verification, and swarm orchestration. Nothing inside `research/` is ever imported by `typst/` or rendered onto printed book pages.

## Directory Layout

- `VERIFICATION_PROTOCOL.md` — Primary-source hierarchy, provenance schema, Maker–Checker separation, and UPSC Prelims adversarial audit checklist.
- `tracker.json` — Machine-readable status registry across all 134 institutions from `data/roster.json` (`pending` → `researched` → `verified` / `flagged`).
- `sources/NNN_<slug>.sources.json` — Per-institution citation & verification sidecar (exact Article/Act/Section citations, primary URLs, verifier verdict, and flagged ambiguities).
- `audit.py` — Deterministic Python validator checking roster alignment, schema completeness, provenance coverage, unresolved flags, and banned print artifacts.
- `SWARM_RUNBOOK.md` — Batch shards, worker/verifier prompt templates, and next-session Overseer kickoff runbook.
- `pilot_audit_report.md` — Findings from the adversarial audit of the 5 pilot benchmarks (`#005`, `#021`, `#044`, `#088`, `#092`).

## Quick Commands

```bash
# Audit all populated institutions + provenance sidecars
python3 printed/indian-institutions/research/audit.py

# Initialize or refresh tracker.json from data/roster.json & existing files
python3 printed/indian-institutions/research/audit.py --sync-tracker

# Audit a specific Part (1..7)
python3 printed/indian-institutions/research/audit.py --part 1
```
