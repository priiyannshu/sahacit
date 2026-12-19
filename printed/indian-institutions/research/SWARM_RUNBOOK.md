# Swarm Runbook — Research & Credibility Verification (Next Session)

> **Purpose**: Hand off a clean, ready-to-launch multi-agent research & adversarial verification pipeline to a fresh **Overseer** session.  
> **Session Goal**: Gather, organize, and verify **all 134 institution records** (`data/institutions/*.json` + `research/sources/*.sources.json`) to **0 errors and 0 unresolved flags**. **Do NOT construct/compile the final PDF book in the research session**—that happens in the subsequent book-assembly session once all 134 entries are verified.

---

## 1. Roles & Effort Levels

| Role | Agent Type & Effort | Ownership |
|---|---|---|
| **Overseer (Main Session)** | Parent conversation (`High` — **Gemini 4 Hydrogen (High)**) | Coordinates Batch 0-Fix + Batches 1–7, runs `research/audit.py`, resolves `FLAGGED` conflicts, enforces cross-entry twin consistency, and reports Part checkpoints to the user. |
| **Domain Researchers** | `invoke_subagent` (`TypeName: "self"`, `Model: "inherit"`) | 1 worker per 5–7 institution cluster. Searches Tier 1/2 primary sources (`search_web`), authors `data/institutions/NNN_<slug>.json`, writes `research/sources/NNN_<slug>.sources.json` (`overall_status: "DRAFT"`). **Never verifies its own cluster.** |
| **Adversarial Verifiers** | `invoke_subagent` (`TypeName: "self"`, `Model: "inherit"`) | 1 independent worker per completed cluster (different subagent from the Researcher). Runs the 10-point trap checklist in `research/VERIFICATION_PROTOCOL.md`, fixes verified errors directly in `data/institutions/*.json` (or leaves disputed ambiguities `FLAGGED`), and updates `.sources.json` to `VERIFIED` or `FLAGGED`. |
| **Deterministic Gate** | `research/audit.py` (Python stdlib) | Enforces `schema.json`, `roster.json` parity, banned-phrase checks, `.sources.json` completeness, and updates `research/tracker.json`. |

---

## 2. Batch & Cluster Shards (All 134 Institutions)

Run **Batch 0-Fix first**, then execute **1 Part at a time** (spawning the Part's clusters in parallel, running `audit.py`, then spawning independent Adversarial Verifiers in parallel):

### Batch 0-Fix — Patch & Promote the 5 Pilot Benchmarks
- **Cluster 0A (5 entries)**: `#005` Parliament, `#021` ECI, `#044` RBI, `#088` NGT, `#092` WCCB  
  *Apply all corrections recorded in `research/pilot_audit_report.md` and `research/sources/*.sources.json`, re-verify amended clauses, and promote to `VERIFIED`.*

### Batch 1 — Part I: Core Constitutional Organs & Federal Spine (19 remaining)
- **Cluster 1A (6)**: `#001` President, `#002` Vice-President, `#003` PM/CoM/Cabinet Committees, `#004` PMO/PSA, `#006` Parliamentary Committees, `#007` Supreme Court & Collegium
- **Cluster 1B (6)**: `#008` High Courts & Subordinate Judiciary, `#009` Governor, `#010` State Legislature/CM/CoM, `#011` AGI/SGI, `#012` Advocate General, `#018` Inter-State Council
- **Cluster 1C (7)**: `#013` PRIs/SEC/SFC/PESA, `#014` ULBs/DPC/MPC, `#015` 5th & 6th Schedule TAC/ADC, `#016` Finance Commission, `#017` GST Council, `#019` Zonal Councils/NEC, `#020` NITI Aayog

### Batch 2 — Part II: Elections, Integrity, Audit & Rights Watchdogs (22 remaining)
- **Cluster 2A (7)**: `#022` Delimitation Commission, `#023` CAG, `#024` CGA, `#025` UPSC/SPSC/JPSC, `#026` Lokpal/Lokayuktas, `#027` CVC, `#028` CBI
- **Cluster 2B (8)**: `#029` ED, `#030` CIC/SIC, `#031` NHRC/SHRC, `#032` NCSC, `#033` NCST, `#034` NCBC, `#035` NCW, `#036` NCPCR
- **Cluster 2C (7)**: `#037` NCM, `#038` Special Officer Linguistic Minorities, `#039` NCSK, `#040` CCPD, `#041` NALSA/Lok Adalats, `#042` Law Commission, `#043` SSC & CBC

### Batch 3 — Part V: Environment, Wildlife, Forests, Water & Disaster (17 remaining — *High-Yield Sprint*)
- **Cluster 3A (6)**: `#089` NBWL, `#090` NTCA, `#091` CZA, `#093` NBA/SBB/BMC, `#094` National CAMPA, `#095` CPCB/SPCB
- **Cluster 3B (6)**: `#096` CAQM, `#097` GEAC, `#098` CGWA/CGWB, `#099` Central Water Commission, `#100` National Ganga Council/NMCG, `#101` NCZMA
- **Cluster 3C (5)**: `#102` PPV&FRA, `#103` AWBI, `#104` BSI/ZSI/FSI, `#105` NDMA/NDRF/NIDM, `#106` AERB

### Batch 4 — Part III: Monetary, Financial, Tax & Capital Markets (21 remaining)
- **Cluster 4A (7)**: `#045` SEBI, `#046` IRDAI, `#047` PFRDA, `#048` IFSCA, `#049` IBBI, `#050` FSDC, `#065` NFRA
- **Cluster 4B (7)**: `#051` NABARD, `#052` SIDBI, `#053` NHB, `#054` EXIM Bank, `#055` NaBFID, `#056` DICGC, `#057` NPCI
- **Cluster 4C (7)**: `#058` FIU-IND, `#059` CBDT, `#060` CBIC, `#061` NSC & NSSO, `#062` CACP, `#063` NCDC, `#064` FSIB

### Batch 5 — Part IV: Commerce, Competition, Infrastructure & Regulators (22 entries)
- **Cluster 5A (7)**: `#066` CCI, `#067` TRAI, `#068` CERC, `#069` PNGRB, `#070` AERA, `#071` DGCA/BCAS, `#086` BEE
- **Cluster 5B (8)**: `#072` FSSAI, `#073` BIS, `#074` FCI, `#075` WDRA, `#076` CCPA, `#077` RERA, `#078` NHAI, `#079` IWAI
- **Cluster 5C (7)**: `#080` DGFT, `#081` APEDA/MPEDA, `#082` Commodity Boards Cluster, `#083` KVIC, `#084` QCI/NPC, `#085` DGTR, `#087` NSDC/NCVET

### Batch 6 — Part VI: Defence, Security, Space, Atomic & Digital/Science (14 entries)
- **Cluster 6A (7)**: `#107` NSC/NSA/NSCS, `#108` CDS/DMA, `#109` NIA, `#110` NCB, `#111` CAPFs/Assam Rifles, `#118` CERT-In/NCIIPC, `#119` UIDAI
- **Cluster 6B (7)**: `#112` ISRO/IN-SPACe/NSIL, `#113` AEC/DAE, `#114` DRDO, `#115` ANRF, `#116` CSIR, `#117` ICAR/ICMR, `#120` DPBI

### Batch 7 — Part VII: Tribunals, Education, Culture, Media & Professions (14 entries)
- **Cluster 7A (7)**: `#121` NCLT/NCLAT, `#122` SAT/TDSAT, `#123` AFT/CAT, `#124` Bar Council of India, `#125` NMC, `#126` ICAI & Sister Institutes, `#134` EPFO/ESIC
- **Cluster 7B (7)**: `#127` UGC/AICTE, `#128` NCERT/CBSE, `#129` Press Council of India, `#130` CBFC, `#131` Prasar Bharati, `#132` ASI, `#133` National Akademis & IGNCA

---

## 3. Worker Prompt Templates

### A. Domain Researcher Prompt Template
```text
You are a Domain Researcher for Cluster <CLUSTER_ID> of Indian Institutions (UPSC Prelims 2027).

Read first:
- printed/indian-institutions/SPEC.md
- printed/indian-institutions/data/schema.json
- printed/indian-institutions/data/roster.json
- printed/indian-institutions/research/VERIFICATION_PROTOCOL.md
- printed/indian-institutions/research/pilot_audit_report.md

Your assigned entries: <LIST OF #NNN id — Name (recommended layout_mode)>

Mandatory Rules:
1. For each entry, research Tier 1/Tier 2 primary sources via search_web (indiacode.nic.in, legislative.gov.in, egazette.gov.in, cabsec.gov.in, sci.gov.in, prsindia.org, pib.gov.in, *.gov.in).
2. Always check ENACTED Acts & official floor amendments (2023–2026) rather than introduced Bills, including Tribunals Reforms Act 2026 (Act 17 of 2026) and 2023–2024 decriminalization appeals where applicable.
3. Read bare-act composition lists, provisos, exemptions, and delegated-power sections verbatim; distinguish statutory mandates from rules/conventions; never blend asymmetric sub-organs into one statement.
4. Write `printed/indian-institutions/data/institutions/NNN_<slug>.json` strictly matching `data/schema.json` and `data/roster.json` (`id`, `order`, `part`, `acronym`). Zero incumbent personal names, zero placeholder/TODO text.
5. Write `printed/indian-institutions/research/sources/NNN_<slug>.sources.json` with all 8 required claim keys, exact Article/Act/Section citations, clean canonical Tier 1/2 URLs (resolve search redirect URLs), and `overall_status: "DRAFT"` (or `"FLAGGED"` if you hit an unresolved ambiguity).
6. Reply with a concise summary of files written and any ambiguous statutory points for the verifier.
```

### B. Adversarial Verifier Prompt Template
```text
You are an independent Adversarial Verifier for Batch/Cluster <CLUSTER_ID>. You did NOT draft these files—your job is to break them against primary law.

Read first:
- printed/indian-institutions/research/VERIFICATION_PROTOCOL.md
- printed/indian-institutions/research/pilot_audit_report.md
- For each entry in your cluster: `data/institutions/NNN_<slug>.json` and `research/sources/NNN_<slug>.sources.json`.

Your assigned entries: <LIST OF #NNN id>

Mandatory Verification Steps:
1. Run targeted `search_web` checks against Tier 1/Tier 2 sources trying to disprove every high-risk UPSC Prelims claim using the 10-Point Adversarial Trap Checklist:
   - Enacted Act vs introduced Bill (2023–2026), incl. Tribunals Reforms Act 2026 (Act 17 of 2026)
   - Exact Nodal Ministry (Allocation of Business Rules)
   - Exact Chair/Members/Quorums/Qualifications/Provisos (watch Ph.D., Customs/CGST, ex-officio vs convention)
   - Selection Committee, Tenure, Age Cap, Reappointment, Cooling-off Exemptions, Removal Parity
   - Schedule exclusions, Adjudicating Officer 60-day appeals, Appellate pathway, Twin-table consistency
2. If you confirm a clear factual error or omission, **fix it directly** in `data/institutions/NNN_<slug>.json`, mark that claim `"CORRECTED"` in `research/sources/NNN_<slug>.sources.json` with exact statutory proof & canonical URL, and clear `unresolved_flags` for resolved items.
3. If two Tier 1/Tier 2 sources genuinely conflict or a 2026 rule remains unnotified/ambiguous, mark that claim `"FLAGGED"`, set `overall_status: "FLAGGED"`, and log the exact conflict in `unresolved_flags`—never guess.
4. Once all 8 claims are verified/corrected with zero unresolved flags, set `overall_status: "VERIFIED"`, `verified_by: "<your-role>"`, `last_verified: "<YYYY-MM-DD>"`.
5. Run `python3 printed/indian-institutions/research/audit.py --part <PART_NO>` before replying.
6. Reply concisely with: verified count, every correction made, and any `FLAGGED` escalations.
```

---

## 4. Next-Session Overseer Kickoff Prompt (Copy-Paste to Start Fresh Session)

> Paste this in a fresh session inside `printed/indian-institutions/` on **Gemini 4 Hydrogen (High)**:

```text
You are the Overseer for the Research & Credibility Verification phase of Book 1 (Indian Institutions, 134 entries). Do NOT compile or construct the final PDF book in this session—our goal is 100% researched, organized, and adversarially verified data + provenance sidecars across all 134 entries.

First, read:
- printed/indian-institutions/RESEARCH_PLAN.md
- printed/indian-institutions/research/VERIFICATION_PROTOCOL.md
- printed/indian-institutions/research/pilot_audit_report.md
- printed/indian-institutions/research/SWARM_RUNBOOK.md
- printed/indian-institutions/research/tracker.json

Execution Protocol:
1. Start with **Batch 0-Fix**: Launch a fixer/verifier subagent (`TypeName: "self"`, `Model: "inherit"`) to apply all verified corrections from `pilot_audit_report.md` and `research/sources/*.sources.json` to the 5 pilot JSONs (`#005`, `#021`, `#044`, `#088`, `#092`), re-verify updated clauses, and promote all 5 to `VERIFIED` via `python3 research/audit.py --sync-tracker`.
2. Then proceed batch-by-batch (`Batch 1` -> `Batch 2` -> `Batch 3` -> `Batch 4` -> `Batch 5` -> `Batch 6` -> `Batch 7` per `SWARM_RUNBOOK.md`).
3. For each Batch:
   - Spawn parallel Domain Researcher subagents (`self`, `inherit`) for the Part's clusters.
   - Run `python3 research/audit.py --part <N> --sync-tracker`.
   - Spawn independent Adversarial Verifier subagents (`self`, `inherit`, one per cluster—never the same subagent that drafted it).
   - Run `python3 research/audit.py --part <N> --strict-flags --sync-tracker`, verify cross-entry `twin_comparison` consistency, and give me a concise checkpoint summary (verified count, key 2023–2026 updates, and any `FLAGGED` items needing my decision) before starting the next Batch.
```
