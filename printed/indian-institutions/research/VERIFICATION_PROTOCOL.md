# Verification Protocol — Indian Institutions (UPSC Prelims 2027)

Every entry in `data/institutions/NNN_<slug>.json` must survive adversarial primary-source verification before entering the final book build.

---

## 1. Source Credibility Hierarchy

1. **Tier 1 — Primary Legal & Official Government Sources (Mandatory for Core Facts)**
   - Constitution of India (`legislative.gov.in`, `constitutionofindia.net`)
   - Bare Acts & Amendments (`indiacode.nic.in`, `egazette.gov.in`, `legislative.gov.in`)
   - Government of India Allocation of Business Rules (`cabsec.gov.in`) for exact **Nodal Ministry / Department**
   - Supreme Court & High Court Judgments (`sci.gov.in`, `indiankanoon.org` cross-checked with SC/official summaries)
   - Official Institutional Portals (`*.gov.in`, `*.nic.in`, `rbi.org.in`, `sebi.gov.in`, `eci.gov.in`, etc.)
2. **Tier 2 — Official Legislative & Policy Syntheses (Allowed for Amendments & Summaries)**
   - PRS Legislative Research (`prsindia.org`)
   - Press Information Bureau (`pib.gov.in`)
   - Law Commission Reports, Parliamentary Standing Committee Reports, Annual Reports laid in Parliament
3. **Tier 3 — Textbooks & Coaching Notes (Trap Mining ONLY)**
   - Never rely on coaching memory or static notes for tenure, age limits, nodal ministries, selection panels, or amendment status. Use them solely to identify **common student misconceptions** for `traps.common_traps`.

---

## 2. Provenance Sidecar Schema (`research/sources/NNN_<slug>.sources.json`)

Every researched institution requires a companion sidecar file in `research/sources/` with exact provenance for high-risk Prelims claims:

```json
{
  "id": "election-commission-of-india",
  "order": 21,
  "part": 2,
  "overall_status": "VERIFIED",
  "researched_by": "batch-pilot",
  "verified_by": "verifier-pilot",
  "last_verified": "2026-11-25",
  "claims": {
    "legal_basis_and_amendments": {
      "citation": "Constitution Part XV, Art. 324–329; CEC & Other ECs Act, 2023",
      "sources": ["https://www.indiacode.nic.in/...", "https://prsindia.org/..."],
      "status": "VERIFIED",
      "notes": ""
    },
    "nodal_ministry_and_hq": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" },
    "composition_and_eligibility": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" },
    "selection_and_appointment": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" },
    "tenure_age_and_reappointment": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" },
    "removal_and_salary": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" },
    "mandate_exclusions_and_appeals": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" },
    "genesis_and_landmark_cases": { "citation": "...", "sources": ["..."], "status": "VERIFIED", "notes": "" }
  },
  "unresolved_flags": []
}
```

### Status Values
- `VERIFIED`: Confirmed directly against Tier 1/Tier 2 sources with zero contradiction.
- `CORRECTED`: Draft had an error, omission, or outdated pre-2026 rule that was corrected with citation.
- `FLAGGED`: Sources conflict, a 2025–2026 bill/rule is pending notification, or statutory silence vs convention is ambiguous. **Must be listed in `unresolved_flags` and escalated to the Overseer/User.**

---

## 3. Maker–Checker Separation & The 10-Point Adversarial Trap Checklist

A Research Agent **cannot** verify its own work. An independent **Adversarial Verifier** must run live `search_web` checks trying to **disprove** every entry against these 10 failure modes:

1. **Constitutional vs. Statutory vs. Executive Confusion** (e.g., ECI vs CBI vs NITI Aayog; Constitutional-derived vs purely Statutory).
2. **2023–2026 Statutory & Judicial Overturns (Enacted Act vs. Introduced Bill Check!)**:
   - Always verify the **final enacted Act & official floor amendments** (`Act No. X of 20XX` on `indiacode.nic.in` / `egazette.gov.in`)—never stop at a PRS *introduced Bill* brief:
     - *CEC & Other ECs Act, 2023 (Act 49 of 2023)* — verify exact enacted Search Committee, Selection Panel, salary parity, and immunity clauses rather than Bill-stage drafts
     - *Tribunals Reforms Act, 2026 (Act 17 of 2026)* & *Madras Bar Association v. UoI (Nov 2025, 2025 INSC 1330)* — verify National Tribunals Commission (NTC) governance, tenure/age caps, reappointment, and removal across all covered tribunals
     - *Anusandhan NRF Act, 2023*, *DPDP Act, 2023*, *Telecommunications Act, 2023*
     - *Jan Vishwas Act, 2023*, *Biological Diversity (Amendment) Act, 2023*, *Forest (Conservation) Amendment Act, 2023*, *Water (Amendment) Act, 2024* (including Adjudicating Officer penalties & 60-day tribunal appeals) & *Taxation Laws (Amendment) Act, 2017* (cess repeals)
     - *106th Constitutional Amendment (2023)* (including Art. 239AA NCT of Delhi) & *BNS / BNSS / BSA (2023/2024)* criminal code replacements
     - *Payments Regulatory Board (commenced 9 May 2025 via Finance Act 2017 Secs. 152–153)* & 2026 RBI CPI inflation target renewal
3. **Nodal Ministry / Department Traps** (e.g., DoPT vs MHA vs Law & Justice vs MoEFCC vs Animal Husbandry vs Consumer Affairs).
4. **Exact Member Counts, Bare-Act Sub-Clauses & Ex-Officio Chairs** (read complete `(a)–(f)` lists, provisos, exemptions, and delegated-power lists; never omit statutory ranks or mandatory degrees).
5. **Constitutional/Statutory Silence vs. Rules/Convention & Composite-Organ Splits** (explicitly distinguish what the Constitution/Act fixes vs rules/convention; never blend asymmetric organs like LS vs RS or RBI vs MPC vs PRB into one generalized rule).
6. **Selection Committee Composition** (exact inclusion/exclusion of CJI, LoP in LS vs largest opposition party, RS Deputy Chair/Speaker, Minister).
7. **Tenure, Upper Age Cap & Reappointment Bar** (especially combined tenure rules and post-retirement govt employment bars).
8. **Removal Threshold Parity** (SC/HC Judge impeachment vs SC inquiry on Presidential reference vs CEC recommendation vs Executive pleasure).
9. **Jurisdictional Exclusions & "CANNOT Do" Boundaries** (Schedule-I exclusions, local body polls, armed forces exclusions, advisory vs binding recommendations).
10. **Appellate Pathways & Twin Consistency** (SAT vs NCLAT vs TDSAT vs SC direct appeal vs HC writ; ensuring `twin_comparison` tables never contradict sibling JSON entries).

---

## 4. Hard Content Prohibitions (for `data/institutions/*.json`)

- **No volatile personal names** of current officeholders (structural roles & statutory qualifications only).
- **No AI/build/meta strings** (`"Pilot"`, `"TODO"`, `"TBD"`, `"check post-"`, `"verify later"`, `"verified by agent"`, build dates).
- **Clean Canonical URLs in Sidecars**: Record direct canonical Tier 1/Tier 2 URLs (`indiacode.nic.in`, `legislative.gov.in`, `egazette.gov.in`, `sci.gov.in`, `prsindia.org`, `pib.gov.in`, `*.gov.in`) in `research/sources/*.sources.json` rather than raw search-redirect URLs.
- **No silent guessing**: If a sub-clause or 2026 rule cannot be verified via Tier 1/2 sources, log it in `unresolved_flags` inside the `.sources.json` sidecar and escalate to the Overseer.
