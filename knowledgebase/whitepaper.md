# Whitepaper: Forensic Detection of AI-Generated & Humanized Academic Writing

## 1. Executive Summary
University knowledge-testing assessments—short-answer exams, take-home essays, and analytical responses—are increasingly compromised by large language models (LLMs) and "humanizer" tools that paraphrase LLM output to evade naive perplexity detectors.

This suite implements an **AI-first reverse-humanizer**: instead of relying on brittle single-score perplexity thresholds, it combines **quantitative stylometry** with **epistemic and structural forensics** to detect both raw AI text and post-processed ("humanized") AI text, whether or not reference sources are available.

## 2. Why Naive Detectors Fail
1. **Perplexity-only detectors** penalize clear, formal academic writing and non-native English (ESL) writers who use predictable, textbook-standard phrasing.
2. **Humanizers** inject superficial noise (contractions, synonyms, occasional typos) that lowers perplexity/burstiness scores without altering the underlying LLM **macro-structure** or **epistemic flatness**.

## 3. Theoretical Basis of the Reverse Humanizer

### 3.1 Burstiness & Cadence Uniformity
Human writers alternate between short, punchy assertions and long, complex, sometimes meandering clauses. LLMs—even when prompted to vary length—tend toward a **narrower standard deviation** in sentence length and a **predictable clause-opening distribution**.

### 3.2 Epistemic Flatness (The Knowledge-Testing Tell)
In knowledge-testing prompts, human students exhibit **asymmetric mastery**:
- They go deep on concepts they studied or care about.
- They hedge awkwardly, rush, or make localized conceptual leaps on weaker areas.

LLMs exhibit **uniformly competent smoothness**: every sub-point receives roughly equal word count, balanced pros/cons, and risk-free abstractions (*"plays a pivotal role"*, *"underscores the importance of"*).

### 3.3 Reverse-Humanizer Fingerprints
When AI text is passed through a humanizer:
- **Lexical mismatch:** Informal contractions (*don't, it's*) coexist with stiff, high-register LLM transitions (*Furthermore, Conversely, In essence*).
- **Intact macro-skeleton:** The 3-bullet or 3-clause symmetrical triad remains, even if the words inside each clause are swapped for synonyms.
- **Hollow specificity:** Concrete-sounding examples remain generic (*"for instance, a company might..."* rather than naming a specific case, date, or mechanism).

## 4. Ethical Use & Limitations
- **Not standalone proof of misconduct.** Detection scores are probabilistic triage signals, not definitive verdicts.
- **Minimum length:** Texts under 120 words lack sufficient statistical power; treat results on short answers as directional only.
- **Recommended action:** Use flagged signals to formulate **targeted oral or follow-up questions** asking the student to explain *why* they chose a specific framing or example.
