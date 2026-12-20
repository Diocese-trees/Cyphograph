# Cyphograph Technical Research Report — Summary & Architectural Upgrades

*Distilled from the 22-page Cyphograph Technical Research Report (88 works cited).*

## Core Architectural Takeaways
1. **Layered, Auditable Triage (Not a Binary Verdict):**
   - Text-only detection has mathematical size-power bounds (Garland, `arXiv:2603.20254`). Cyphograph must operate as a **probabilistic triage instrument** paired with oral follow-up questions.
2. **Tier 1 Zero-Dependency Stdlib Core (`scripts/analyze.py`):**
   - **Unicode Integrity & Normalization:** Strip zero-width/bidi/format characters (`Cf` category), detect mixed-script homoglyphs, and normalize with NFKC to defeat "token shattering" attacks.
   - **Length & Abstention Gate:** Emit `INSUFFICIENT_LENGTH_ABSTAIN` below **250 words** for stylistic authorship scoring (while still allowing Source-Drift checks on short-answer exams).
   - **Register Whiplash Index (RWI):** Measure co-occurrence of high-register syntax (`-tion/-ment/-ity/-ance`, formal transitions) with uniform casual contractions (`it's, we've, they're`) and inter-paragraph contraction variance.
   - **Macro-Skeleton Integrity Score (MSIS):** Combine tricolon density, hollow topic-sentence ratio, paragraph-cadence CV, and anchor-to-syntax ratio.
   - **Compression & Lexical Repetition (`zlib`):** Normalized compression distance + adjacent-sentence bigram/trigram overlap.
   - **Epistemic Variance (Source-Optional):** Per-paragraph concrete anchor density dispersion, propositional compression ratio, and stance/hedging localization.
   - **Source-Grounded Claim-Attribution (When Readings Provided):** Pure-Python BM25/TF-IDF chunk retrieval + EAV/ORR entity & date drift tags (`SUPPORTED_EXACT`, `NUMERIC_OR_DATE_DRIFT`, `ENTITY_SWAP`, `UNGROUNDED_PARAMETRIC`, `QUOTED_MISMATCH`).
   - **ESL & Dialect Protective Attenuation:** Attested L1-transfer morphology and UK/South Asian academic lexis (*kindly, perusal, revert, programme, analyse*) act solely as non-penalizing context—never as anomaly triggers.
   - **Conformal Calibration Layer:** Length-binned and population-aware conformal quantile tables (MCP / PACT-M) locked at `α <= 0.05`.
3. **Tier 2 Optional Local Surrogate Plugins (Disabled by Default):**
   - Pluggable local LM features: **DivEye** (9D surprisal-moment vector), **Huber-clipped** likelihood ratios, and **NormDetect** per-section guard blending.
4. **150-Sample Stratified Benchmark Schema:**
   - `5 authorship regimes × 3 task types × 2 topic clusters × 5 samples = 150 samples` (+ 50-sample calibration split), matched within `±10%` word count per task bin.
