# Project Transition: `vu` → `sahacit`

> **Date**: 2026-08-30  
> **Status**: Approved for migration  
> **Selected Domain**: `sahacit.org`  

---

## 1. The New Identity

* **Name**: **sahacit** (सहचित्)
* **Pronunciation**: *Saha-chit* (`ci` = *chi*, following classical IAST Sanskrit & Latin phonetics)
* **Etymology**:
  * **सह (Saha)**: Together, companion, symbiotic, alongside.
  * **चित् (Cit)**: Pure consciousness, perception, cognition (root *cit* = to perceive, know, understand).
* **Core Philosophy**: **"Symbiotic Cognition"** — a lifelong epistemic engine where artificial intelligence and human cognition co-evolve, with machine intelligence serving to calibrate and expand human understanding rather than replacing it.

---

## 2. Target Domain & Infrastructure

* **Primary Domain**: `sahacit.org` (wholesale registrar pricing on Cloudflare Registrar at ~$8.50/yr)
* **Platform**: Cloudflare Workers / Pages / Edge infrastructure

---

## 3. Migration Checklist

- [x] **Directory / Repo Root**:
  - Directory renamed: `/home/deadpool/omniverse/vu` → `/home/deadpool/omniverse/sahacit`.
  - Virtualenv patched: `.venv/bin/*` shebangs and activation scripts updated to `/home/deadpool/omniverse/sahacit`.
  - Git remote: ready for remote assignment when created.

- [x] **Documentation**:
  - `README.md`: Header and references updated to `# sahacit — Symbiotic Cognition (सहचित्)`.
  - `docs/FOUNDATION.md`: Header tag and identity updated to `sahacit`.
  - `docs/MASTER_PLAN.md`: Title, headers, and paths updated to `sahacit`.
  - `heritage/README.md`: Introductory notes and philosophy updated to `sahacit`.

- [x] **Web & App Config**:
  - `web/package.json`: Set name to `"sahacit"`.
  - `web/index.html`: Set title to `<title>sahacit — symbiotic cognition</title>`.
  - `web/README.md`: Updated to describe sahacit web interface.
  - `web/src/components/NotebookView.tsx`: Updated auth token to `sahacit-dev`.

- [x] **Scripts & Tooling**:
  - `jupyter_server_config.py`: Updated token to `sahacit-dev`.
  - `start.sh`: Updated with dynamic `$ROOT_DIR` resolution, `sahacit-dev` token, and `sahacit-tutor` tmux session.
