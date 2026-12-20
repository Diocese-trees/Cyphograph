# Cyphograph

> **Cyphograph** is an AI-first forensic writing skill and reverse-humanizer for university knowledge-testing assessments—built to evolve into a local-first (AI & non-AI enabled) tool that detects whether slop was left behind by a humanizer.
>
> **Core Ethos:** *Write your own content. Don't rely heavily on AI to draft, restructure, and then strip AI just to reimprint your voice.*

---

## What Cyphograph Does Today (Skill + Stylometric Engine)
- **Reverse-Humanizer Detection:** Looks past injected contractions, synonym swaps, and surface typos to flag intact LLM macro-structures (symmetrical 3-part triads, hollow topic sentences, register whiplash).
- **Source-Optional Forensics:**
  - *With sources:* Checks claim-to-source alignment and catches plausible-sounding synthesis that drifts from the actual readings.
  - *Without sources:* Evaluates epistemic depth, concrete mechanisms vs. encyclopedic smoothness, and asymmetric student mastery.
- **6-Dimension Forensic Rubric (`0–100`):** Scores submissions across Lexical & Phraseological, Syntactic & Rhythm, Structural & Rhetorical, Epistemic & Knowledge-Testing, Citation & Source Forensics, and Human-Noise & Imperfection signals.
- **Zero-Dependency Stylometric Engine (`scripts/analyze.py`):** Computes burstiness (sentence-length CV), Type-Token Ratio, em-dash density, weighted AI-ism hits, and structural regex matches locally in milliseconds.
- **Built-In False-Positive Guardrails:** Enforces length-based confidence caps (`< 120` words = Low confidence) and ESL/formal-register protections so non-native English writers aren't penalized for textbook transitions.
- **Actionable Instructor Triage:** Outputs a calibrated verdict band, exact supporting quotes, counter-evidence, and targeted oral follow-up questions.

## Repository Structure
- `SKILL.md` — AI-first forensic skill instructions for agents.
- `ROADMAP.md` — Development plan for both the current skill and the future local-first tool.
- `knowledgebase/` — `whitepaper.md`, `taxonomy.md`, `rubric.md`, `calibration-guide.md`, `research-plan.md`, and `notebook-briefing.md`.
- `patterns/` — `banned-phrases.json` and `structural-signatures.json`.
- `dataset/samples.jsonl` — Labeled benchmark samples (`human`, `ai`, `humanized_ai`).
- `scripts/analyze.py` — Zero-dependency Python stylometric & pattern analyzer.
- `tests/test_analyze.py` — Benchmark verification tests.

## Quickstart
```bash
python scripts/analyze.py --file path/to/submission.txt
python tests/test_analyze.py
```
