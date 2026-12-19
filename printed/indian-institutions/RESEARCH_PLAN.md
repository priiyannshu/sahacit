# Research & Production Plan — Indian Institutions (All 134 Entries)

Working roadmap for researching, verifying, and generating all **134 institution dossiers** inside `printed/indian-institutions/`.

---

## 1. Two-Phase Separation (Research & Verification → Book Construction)

1. **Research & Credibility Verification Phase (`research/`)**:
   - Gather primary-source facts into `data/institutions/NNN_<slug>.json` + companion provenance sidecars in `research/sources/NNN_<slug>.sources.json`.
   - Enforce Tier 1/Tier 2 primary-source citations, Maker–Checker separation (independent **Domain Researchers** + **Adversarial Verifiers**), and deterministic validation via [`research/audit.py`](research/audit.py).
   - See [`research/VERIFICATION_PROTOCOL.md`](research/VERIFICATION_PROTOCOL.md), [`research/pilot_audit_report.md`](research/pilot_audit_report.md), and [`research/SWARM_RUNBOOK.md`](research/SWARM_RUNBOOK.md).
2. **Book Construction Phase (`build.py` + `typst/`)**:
   - Runs **only after** all 134 entries pass `python3 research/audit.py --strict-flags` with zero errors and zero unresolved flags.

---

## 2. Ground Rules for Research & Authoring

1. **Verify Against Enacted Primary Statutes & 2023–2026 Amendments**:
   - Never rely on coaching memory or introduced Bill summaries—verify the **enacted Act (`Act No. X of 20XX`)** and official floor amendments on `indiacode.nic.in`, `legislative.gov.in`, `egazette.gov.in`, `sci.gov.in`, `cabsec.gov.in`, `prsindia.org`, and `pib.gov.in`.
   - Key 2023–2026 milestones to verify where relevant: *CEC & Other ECs Act, 2023 (Act 49 of 2023)*, *Tribunals Reforms Act, 2026 (Act 17 of 2026)* & *Madras Bar Association v. UoI (Nov 2025)*, *Bharatiya Nyaya/Nagarik/Sakshya Sanhitas*, *Anusandhan NRF Act 2023*, *DPDP Act 2023*, *Biological Diversity Amendment 2023*, *Forest Conservation Amendment 2023*, *Water Amendment 2024*, *Jan Vishwas Act 2023*, *Telecommunications Act 2023*, *Payments Regulatory Board (commenced 9 May 2025 via Finance Act 2017)*, *RBI 2026 CPI renewal (through Mar 2031)*, and *106th Constitutional Amendment 2023*.
2. **File Naming & Schema Compliance**:
   - Name files `data/institutions/NNN_<short_slug>.json` matching `order` and `id` in `data/roster.json` (e.g. `001_president-of-india.json` through `134_epfo-and-esic.json`) and companion `research/sources/NNN_<short_slug>.sources.json`.
   - Validate strictly via `python3 printed/indian-institutions/research/audit.py` and `python3 printed/indian-institutions/build.py --no-compile`.
3. **Self-Contained Prelims Quality Bar**:
   - Every entry must answer *who handles what*, *who sits inside*, *how they get appointed & removed*, *what they explicitly CANNOT do*, and *which look-alike twin traps candidates*.
   - Keep main pages free of volatile personal incumbent names (structural roles only) and free of any AI/dev build metadata or hedge placeholders.
4. **Layout Assignment**:
   - Use `"dossier"` for deep constitutional/apex organs spanning 1.5–2+ pages with rich comparison sub-tables (`Parliament`, `Supreme Court`, `President/Governor`, `PRIs/ULBs`, `RBI`, `SEBI`, `CAG`, `UPSC`, `Lokpal`, etc.).
   - Use `"blueprint"` for 1–1.5 page structured institutions benefiting from vector lifecycle/appeal flow strips + 2-column grids (`ECI`, `NGT`, `Finance Commission`, `NHRC`, `CVC`, `CCI`, `TRAI`, `NBWL`, `NTCA`, `NBA`, `UIDAI`, `DPBI`, etc.).
   - Use `"compact"` for crisp, focused statutory/advisory bodies where ~1/2 page covers all 7 blocks cleanly (`WCCB`, `CZA`, `AWBI`, `WDRA`, `BEE`, `CCPD`, etc.).

---

## 3. Batch Execution Plan

| Batch | Scope | Target Entries | Status |
|---|---|---:|---|
| **Batch 0 (Pilot + Audit)** | Spec, Typst Engine & 5 Pilot Benchmarks (`#005`, `#021`, `#044`, `#088`, `#092`) — audited with `pilot_audit_report.md`; fixes queued as Batch 0-Fix | 5 | Audited (`FLAGGED` for Batch 0-Fix) |
| **Batch 1 — Part I** | Core Constitutional Organs, Executive Machinery & Federal Spine (`#001`–`#020`, remaining 19) | 19 | Pending |
| **Batch 2 — Part II** | Elections, Integrity, Audit, Civil Services & Rights Watchdogs (`#022`–`#043`, remaining 22) | 22 | Pending |
| **Batch 3 — Part V** | Environment, Wildlife, Forests, Water & Disaster Authorities *(high-yield Prelims sprint!)* (`#089`–`#106`, remaining 17) | 17 | Pending |
| **Batch 4 — Part III** | Monetary, Financial, Tax & Capital Market Institutions (`#045`–`#065`, remaining 21) | 21 | Pending |
| **Batch 5 — Part IV** | Commerce, Competition, Infrastructure & Sectoral Regulators (`#066`–`#087`) | 22 | Pending |
| **Batch 6 — Part VI** | Defence, Internal Security, Space, Atomic & Digital/Scientific Bodies (`#107`–`#120`) | 14 | Pending |
| **Batch 7 — Part VII** | Tribunals, Education, Culture, Media & Statutory Professions (`#121`–`#134`) | 14 | Pending |
| **Batch 8 — Book Construction** | Full 134-entry Typst compile (`indian_institutions.pdf`), visual spread check, empty-space audit & Master Cross-Indexes verification *(Next Session)* | All 134 | Pending |

---

## 4. Verification Commands

```bash
# Research & Verification Phase (per Part / full repo)
python3 printed/indian-institutions/research/audit.py --sync-tracker
python3 printed/indian-institutions/research/audit.py --part 1 --strict-flags

# Book Construction Phase (after all 134 entries are VERIFIED)
python3 printed/indian-institutions/build.py --output indian_institutions.pdf
```
