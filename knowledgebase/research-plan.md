# Research Plan (for Gemini Notebook)

This research plan is designed to be executed in **Gemini Notebook** to validate, expand, and empirically calibrate the **AI Content Detector Suite (Reverse Humanizer)** for university knowledge-testing assessments.

## Research Objectives
1. **Minimize False Positives** on ESL (especially PK-UK-Hybrid), neurodivergent, and formal academic student writing.
2. **Catch Post-Processed ("Humanized") AI** that evades naive perplexity/burstiness detectors.
3. **Calibrate Knowledge-Testing Signals** (short-answer exams, case analyses, take-home essays) with and without reference sources.

---

## Track 1: Literature & Whitepaper Synthesis
**Goal:** Ground the 6-dimension taxonomy in peer-reviewed stylometry and LLM-detection research.
- **Notebook Prompts:**
  - *"Summarize recent findings on perplexity, burstiness, and syntactic uniformity in LLM-generated academic writing, including known failure modes on non-native English writers."*
  - *"Compare watermarking, zero-shot stylometry, and perturbation-based detection (e.g., DetectGPT) for short-form (150–400 word) university exam answers."*

## Track 2: Humanizer & Evasion Forensics
**Goal:** Catalog how commercial "humanizers" and prompt-engineered personas alter text.
- **Notebook Prompts:**
  - *"Analyze how paraphrasing/humanizer tools modify lexical choice vs. macro-structure. Which structural invariants (e.g., 3-part parallelisms, hollow topic sentences) survive paraphrasing?"*
  - *"Identify register-whiplash markers when casual contractions are injected into high-register LLM prose."*

## Track 3: Knowledge-Testing Epistemic Signals
**Goal:** Distinguish genuine student mastery from encyclopedic LLM smoothness.
- **Notebook Prompts:**
  - *"In university knowledge-testing prompts, what linguistic markers distinguish asymmetric student mastery (deep on known parts, rushed/hedged on weak parts) from uniform LLM competence?"*
  - *"Design a rubric for source-optional claim verification: how to spot plausible-sounding synthesis that drifts from provided course readings."*

## Track 4: Dataset Expansion & Calibration
**Goal:** Expand `dataset/samples.jsonl` from 5 seed samples to 100+ stratified samples.
- **Target Strata:**
  - `human_native` (25 samples)
  - `human_esl` (25 samples — critical for false-positive testing)
  - `ai_raw` (25 samples across GPT/Claude/Gemini)
  - `ai_humanized` (25 samples — paraphrased or persona-prompted)
- **Success Metric:** Achieve `< 5%` false-positive rate on `human_esl` while maintaining `> 85%` recall on `ai_raw` and `> 75%` recall on `ai_humanized`.
