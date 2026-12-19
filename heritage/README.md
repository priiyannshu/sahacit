# Heritage Repository Manifest & Agent Guide

> **Target Audience**: AI Agents, Subagents, and Developers working on sahacit (`sahacit`, formerly `vu`).  
> **Status**: Authoritative Reference · **Location**: `/heritage`  
> **Companions**: [`docs/FOUNDATION.md`](../docs/FOUNDATION.md) (Vision Charter) · [`docs/MASTER_PLAN.md`](../docs/MASTER_PLAN.md) (Construction Blueprint)

---

## 1. Purpose of This Directory

This directory houses all retained content, knowledge ledgers, and reference artifacts migrated from predecessor systems **`22`** (an edge-native UPSC Prelims multi-graph engine on Cloudflare Workers/D1/Vectorize) and **`preach`** (a CTET EVS zero-loss extraction pipeline & NotebookLM steering system).

**CRITICAL RULE FOR ALL AGENTS**:  
Treat `/heritage` as an **immutable, read-only seed archive**. Do **NOT** write new code, caches, or generated outputs into this directory. When using heritage content, extract and transform it into the target sahacit structures (DDC catalog, `.ipynb` notebooks, or local SQLite databases) in their respective workspace locations.

---

## 2. The Philosophical Filter: What sahacit Is and Is Not

**sahacit** is fundamentally different from its predecessor systems. When deciding whether to use or adapt any asset in this directory, evaluate it against the five core architectural tenets:

| Dimension | Predecessors (`22` & `preach`) | sahacit Philosophy | Agent Action |
|---|---|---|---|
| **Primary Interface** | Custom PWA quiz widgets, flashcards, timeline sliders, hyperframes | **The Jupyter Notebook (`.ipynb`) canvas** is the *sole* substrate for reading, derivations, code, and Socratic inquiry. | ❌ Ignore old UI widgets.<br>✅ Convert content into `.ipynb` cells. |
| **Global Catalog** | Forced global Knowledge Graph with precalculated vector cosine similarity edges | **The global catalog is a hierarchical TREE** structured by the Dewey Decimal Classification (DDC: 000–900). | ❌ Do not build global graph edges.<br>✅ Map content to DDC classes. |
| **Personal State** | Pre-baked edge layers in Cloudflare D1 | **The Knowledge Graph belongs ONLY in Personal State**, progressively extracted from the learner's notebooks, paper sketches, and voice notes. | ❌ Do not force static global graph.<br>✅ Use nodes as vocabulary seed for learner KG. |
| **Infrastructure** | Cloudflare Workers, Vectorize, Durable Objects, D1 migrations | **Local-first on laptop/Pi**: local Jupyter Server + local SQLite (`catalog.db` & `personal_state.db`) + local CLI (`agy` / `nlm`). | ❌ Discard Cloudflare/Vectorize code.<br>✅ Use local SQLite & Jupyter REST API. |
| **Pedagogy** | High-speed 10s drill quizzes & multiple-choice memorization | **Active friction**: derivation, code execution, personal notes, Socratic dialogue. | ❌ Discard speed-drill formats.<br>✅ Embed PYQs as formative notebook checks. |

---

## 3. Detailed Inventory & Relevance Matrix

### 🟢 Tier 1: Canonical Seed Assets (Cold Storage — Preserved for Phase 8 Hydration)

These are high-fidelity, verified intellectual assets that remain in cold storage during system construction and are hydrated in **Phase 8** of `MASTER_PLAN.md`:

| Asset Path | Contents & Volume | Roadmap Role & Consumption Method |
|---|---|---|
| [`library/ncert/`](library/ncert/)<br>[`library/ref/`](library/ref/)<br>[`library/manifest.json`](library/manifest.json) | **671 clean HTML chapters**: 357 NCERT chapters (Economics, Geography, History, Polity, Science) + 314 standard reference book chapters (Laxmikanth, Bipin Chandra, Ramesh Singh, RS Sharma, Satish Chandra, Upinder Singh, Shankar IAS, Constitution). | **Phase 8 (Grand Hydration)**: Raw canonical reading text. Mapped into DDC classes (`300 Social Sciences`, `500 Science`, `900 History & Geography`) in `catalog.db` and converted into markdown cells for starter lecture notebooks. |
| [`knowledge/evs/`](knowledge/evs/) | **77 atomic JSON chapter ledgers** (Classes 3–6 EVS & Bridge Science/Geography) + **7 thematic spiral unit Markdown documents** (`curated_knowledge/`, `units/`). Verified with zero-loss extraction and bilingual Hindi/English terms. | **Phase 8 (Grand Hydration)**: Direct curriculum for the Classes 1–10 calibration phase. Provides deterministic entity ledgers and spiral unit syntheses to generate baseline notebooks. |
| [`surfaces/`](surfaces/) | **46 authored Markdown chapters**: History (11 chronological era packages), Economics (12 chapters), Polity (11 chapters), Geography (12 chapters). | **Phase 8 (Grand Hydration)**: Rich narrative synthesis text placed directly into Markdown cells in lecture notebooks. |
| [`knowledge/pyq/`](knowledge/pyq/) | **2,839 UPSC Prelims PYQs** with 6,064 concept links (`upsc_prelims_pyq.json`, `pyq_links.json`) + complete CTET master bank (`pyq_master_bank.json`, `.md`). | **Phase 8 (Grand Hydration)**: Formative problem sets embedded into notebook code cells (interactive verification) and markdown cells (retrieval practice). |
| [`surfaces/geography-surface/visuals/`](surfaces/geography-surface/visuals/) & WebP illustrations | **High-resolution concept illustrations**: Earth's interior, plate tectonics, seismic waves, continental drift, subduction zones. | **Phase 8 (Grand Hydration)**: Visual aids embedded directly into notebook markdown cells via standard markdown image syntax. |
| [`../pipeline/notebooklm/`](../pipeline/notebooklm/) | **7 Unit steering manifests** + `run_notebooklm_sync.py`. | **Phase 6 & 8**: Prompt engineering templates for batch generating audio overviews, study guides, and formative exercises via NotebookLM (`nlm` CLI). |

---

### 🟡 Tier 2: Reference & Glossary Assets (Repurposed)

Valuable intellectual data, but **must be transformed** before use rather than used in their original schema:

| Asset Path | Contents & Original Purpose | New Role |
|---|---|---|
| [`frontend-data/node_lookup.json`](frontend-data/node_lookup.json)<br>[`knowledge/subjects/`](knowledge/subjects/) | **3,220+ canonical concept nodes** with labels, subject tags, stage tags, and 50–75 word discriminating details. | **Entity Glossary / Lookup (Phase 8)**: Do NOT load into personal state directly. Hydrated into a read-only glossary lookup table for the extraction pipeline to ground learner concepts into canonical IDs. |
| [`knowledge/ontologies/inpho/`](knowledge/ontologies/inpho/) | **InPhO (Indiana Philosophy Ontology) OWL dataset**: 2,200+ thinkers and conceptual relations. | **Subject Taxonomy Reference (Phase 8)**: Reference vocabulary when structuring DDC 100 (Philosophy & Psychology) courses. |

---

### 🔴 Tier 3: Deprecated Formats & Scrap Data (Do Not Rebuild)

These assets were created for superseded paradigms and must **NOT** be used to design new features:

| Asset Path | What It Is | Why It Is Obsolete & What to Do Instead |
|---|---|---|
| [`downstream/pwa_quiz/`](downstream/pwa_quiz/)<br>[`downstream/hyperframes/`](downstream/hyperframes/)<br>[`downstream/unit_1/`](downstream/unit_1/) | Custom PWA quiz engine, state machine player, standalone ledger web app. | **Obsolete**. The Jupyter notebook (`.ipynb`) in CodeMirror 6 is the only UI. Do not build standalone quiz or visual player widgets. |
| [`frontend-data/drill_clusters_*.json`](frontend-data/)<br>[`frontend-data/discrimination_cards_*.json`](frontend-data/) | Fast-paced multiple-choice drill clusters and flashcards (2016–2025). | **Format Obsolete**. Flashcard/quiz-game drilling is rejected. If necessary, salvage the short conceptual descriptions as tooltips/hints, but discard the drill cluster mechanics. |
| [`frontend-data/timeline/`](frontend-data/timeline/) | 23 era JSON bundles for a horizontal UI timeline slider. | **Format Obsolete**. History is categorized as courses and lectures in DDC 900, not a bespoke UI slider widget. |
| [`knowledge/non-temporal/`](knowledge/non-temporal/) (`_parked_from_*`, `_mistagged_from_*`) | Temporary holding bins from older taxonomy partitioning experiments. | **Scrap**. Ignore. The DDC hierarchy replaces this artificial chronological vs non-chronological split. |
| Precalculated `semantic_edges` & BGE vector embeddings | Cosine-similarity graph edges (e.g. connecting Philosophy to CS) and 768-dim embeddings in old D1 dumps. | **Philosophically Rejected**. The global catalog does not need cross-domain graph edges. Connections only exist in the *Personal State* when formed by the learner. |
| [`../pipeline/schemas/`](../pipeline/schemas/)<br>[`../reference-code/cf-worker/`](../reference-code/cf-worker/) | Cloudflare D1 SQL migrations (0001–0004), Cloudflare Worker handlers, Durable Objects (`UPSCTutorAgent`). | **Architecturally Obsolete**. Keep strictly as archival reference code. sahacit runs on local SQLite (`catalog.db`, `personal_state.db`), Jupyter Server, and `agy cli`. |

---

## 4. Agent Instructions: Strict Hydration Boundary (Phase 8 Only)

**CRITICAL DIRECTIVE FOR ALL AGENTS**:  
**DO NOT hydrate heritage data into the system during Phases 1–7.** Build the engines, schemas, UI, and pipelines clean using minimal synthetic/mock test fixtures. Ingestion occurs strictly in **Phase 8**.

When implementing Phase 8 (Grand Hydration), follow these operational mappings:

```
[heritage/library/ & surfaces/] ──▶ [Phase 8: DDC Catalog & Starter .ipynb Notebooks]
[heritage/knowledge/evs/]        ──▶ [Phase 8: Ritual Journey Calibration Courses]
[heritage/knowledge/pyq/]        ──▶ [Phase 8: Embedded Formative Check Cells]
[heritage/frontend-data/nodes]   ──▶ [Phase 8: Canonical Vocabulary for Personal State Extractor]
[pipeline/notebooklm/manifests]  ──▶ [Phase 6 & 8: Batch Audio & Study Guide Generation]
```

1. **During Phases 1–7 (System Construction)**: Build purely with clean, synthetic mock fixtures (e.g. a single dummy course `TEST-101`, mock lectures, dummy concept strings).
2. **During Phase 8 (The Grand Hydration)**: Ingest canonical reading text from `heritage/library/` and `heritage/surfaces/`, wire the 77 EVS ledgers, embed formative PYQs, and populate the concept lookup dictionary.
3. **Never attempt to restore Cloudflare Vectorize, D1 Workers, or PWA quiz frontends.**
