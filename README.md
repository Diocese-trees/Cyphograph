# Cyphograph

> **Cyphograph** is an AI-first forensic writing analyzer and reverse-humanizer built for university knowledge-testing assessments—and a future local-first (AI & non-AI enabled) tool to detect whether slop was left behind by a humanizer. It scans essays, short-answer exams, and take-home responses—with or without reference sources—to surface hidden LLM structural skeletons, epistemic flatness, and post-processed ("humanized") artifacts while protecting ESL and formal academic writers from false positives.
>
> **Core Ethos:** *Write your own content. Don't rely heavily on AI to draft, restructure, and then strip AI just to reimprint your voice.*

## Features
- **Reverse-Humanizer Detection:** Looks past injected contractions, synonym swaps, and surface typos to flag intact LLM macro-structures (symmetrical 3-part triads, hollow topic sentences, and register whiplash).
- **Source-Optional Forensics:**
  - *With sources:* Checks claim-to-source alignment and catches plausible-sounding synthesis that drifts from the actual readings.
  - *Without sources:* Evaluates epistemic depth, concrete mechanism vs. encyclopedic smoothness, and asymmetric student mastery.
- **6-Dimension Forensic Rubric (0–100):** Scores submissions across Lexical & Phraseological, Syntactic & Rhythm, Structural & Rhetorical, Epistemic & Knowledge-Testing, Citation & Source Forensics, and Human-Noise & Imperfection signals.
- **Zero-Dependency Stylometric Engine (`scripts/analyze.py`):** Computes burstiness (sentence-length coefficient of variation), Type-Token Ratio, em-dash density, weighted AI-ism hits, and structural regex matches locally in milliseconds.
- **Built-In False-Positive Guardrails:** Enforces length-based confidence caps (`< 120` words = Low confidence) and ESL/formal-register protections so non-native English writers aren't penalized for textbook transitions.
- **Actionable Instructor Triage:** Outputs a calibrated verdict band, exact supporting quotes, counter-evidence, and targeted oral follow-up questions to verify genuine student understanding.

## Structure
- `SKILL.md` — AI-first forensic skill instructions for agents.
- `knowledgebase/` — `whitepaper.md`, `taxonomy.md`, `rubric.md`, `calibration-guide.md`, and `research-plan.md`.
- `patterns/` — `banned-phrases.json` and `structural-signatures.json`.
- `dataset/samples.jsonl` — Labeled benchmark samples (human, raw AI, humanized AI).
- `scripts/analyze.py` — Zero-dependency Python stylometric & pattern analyzer.
- `tests/test_analyze.py` — Benchmark verification tests.

## Quickstart
```bash
python scripts/analyze.py --file path/to/submission.txt
python tests/test_analyze.py
```
