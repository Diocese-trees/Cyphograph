# Cyphograph Roadmap (Skill & Local-First Tool)

This roadmap outlines what is required for **Cyphograph** to operate reliably as an **AI-first skill today** and to evolve into a **standalone local-first (AI & non-AI enabled) forensic tool**.

---

## Phase 1: Current Skill (`SKILL.md` + `scripts/analyze.py`)
*Goal: Make the skill accurate, fair, and immediately usable by any AI coding/writing agent.*

1. **Stratified Benchmark Dataset (`dataset/samples.jsonl`):**
   - Expand from 5 seed samples to **100+ stratified samples** (`human_native`, `human_esl`, `ai_raw`, `ai_humanized`, `human_ai_edited`).
   - Enforce **topic-based splits** and **length matching (150–400 words)** so the analyzer cannot cheat on topic or length.
2. **False-Positive Calibration:**
   - Benchmark false-positive rate (FPR) on `human_esl` (including PK-UK-Hybrid) and `human_ai_edited` (light grammar polish) with a target `< 5%` FPR.
3. **Source-Optional Claim Verification:**
   - Add a structured prompt/workflow in `SKILL.md` for comparing student claims against provided readings (detecting supportive, insufficient, or contradictory attribution).
4. **Oral Follow-Up Question Generator:**
   - Standardize 2–3 targeted follow-up questions whenever a submission scores `>= 46` so instructors can verify genuine student understanding.

---

## Phase 2: Future Local-First Tool (AI & Non-AI Enabled)
*Goal: Ship a standalone, privacy-preserving desktop/CLI tool that runs 100% locally—with or without an LLM.*

### A. Non-AI (Deterministic) Mode
- **Glass-Box Stylometry Engine:** Expand `analyze.py` to compute 25+ interpretable metrics (POS-tag n-grams, function-word distributions, clause-opening entropy, paragraph-length CV, and register-whiplash detection).
- **Span-Level Localization:** Highlight *which specific sentences or paragraphs* triggered structural or lexical flags rather than outputting a single opaque document score.
- **Batch Triage CLI:** Scan a folder of student submissions (`.txt`, `.md`, `.docx`, `.pdf`) and export a CSV/JSON triage report.

### B. Local-AI Enabled Mode (Optional)
- **Local Model Integration:** Support local SLMs/LLMs (via Ollama / `llama.cpp`) for:
  - Epistemic flatness & asymmetric-mastery evaluation.
  - Zero-shot contrasting-model scoring (Binoculars-style) without sending student data to cloud APIs.
  - Local RAG/source-alignment checking against course readings.

### C. Packaging & Distribution
- Package as an installable Python CLI (`pipx install cyphograph`) with a lightweight local web UI for instructors to review flagged spans, counter-evidence, and oral follow-up prompts side by side.
