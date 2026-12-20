# AI Content Detector Suite (Reverse Humanizer)

An AI-first skill suite, knowledgebase, pattern library, benchmark dataset, and stylometric analyzer designed to detect AI-generated and humanized content in **university knowledge-testing assignments**—with or without reference sources.

## Structure
- `SKILL.md` — AI-first forensic skill instructions for agents.
- `knowledgebase/` — `whitepaper.md`, `taxonomy.md`, and `calibration-guide.md` (including ESL & short-text false-positive guardrails).
- `patterns/` — `banned-phrases.json` and `structural-signatures.json`.
- `dataset/samples.jsonl` — Labeled benchmark samples (human, raw AI, humanized AI).
- `scripts/analyze.py` — Zero-dependency Python stylometric & pattern analyzer.
- `tests/test_analyze.py` — Benchmark verification tests.

## Quickstart
```bash
python scripts/analyze.py --file path/to/submission.txt
python -m unittest tests/test_analyze.py
```
