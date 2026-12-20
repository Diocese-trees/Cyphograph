# Gemini Notebook Session Export & Executive Briefing
**Notebook:** Evaluating Large Language Models in Complex Knowledge Retrieval  
**Date:** December 20, 2026  
**Total Sources:** 21  

---

## Part 1: Executive Summary of All 21 Current Sources

The 21 sources in this notebook span four interconnected pillars: **(A) AI-Generated Text Detection & Academic Integrity**, **(B) Evasion Tactics & Watermarking**, **(C) Knowledge Base QA, RAG & GraphRAG Testing**, and **(D) Research Synthesis & Execution Plans**.

### A. AI-Generated Text Detection & Academic Integrity (7 Sources)
1. **Why AI-Generated Text Detection Fails: Evidence from Explainable AI Beyond Benchmark Accuracy** *(arXiv / URL)*  
   Demonstrates that detectors achieving high in-domain benchmark scores (0.9734 F1 on PAN-CLEF 2025; 0.8025 F1 on COLING 2025) often exploit dataset-specific stylistic cues and formatting artifacts (such as paragraph count or short-text length) rather than true authorship signals, degrading under cross-domain and cross-generator shifts.
2. **[2608.11256] Why AI Detection Fails for Academic Integrity** *(arXiv / ACM AI Leadership Summit 2026)*  
   Shows that commercial detectors flag light, guideline-compliant AI editing at 38–80% while Undetectable AI humanization achieves <4% detection (>96% FNR). Elevated scores track Academic Word List density and long tokens rather than misconduct, making detector scores unsuitable as standalone evidence.
3. **Style as a Confound: False Positives in AI Detection of Non-Native Academic Writing** *(arXiv / EMNLP 2026)*  
   Evaluates 135,389 paired non-native and professionally edited academic manuscripts across 13 detectors (0.0%–100.0% baseline FPR), proving that linguistic refinement systematically shifts detector scores in contradictory directions even when authorship and content are fixed.
4. **[2601.03812] AI Generated Text Detection** *(arXiv 2026)*  
   Benchmarks TF-IDF, BiLSTM, and DistilBERT (0.96 ROC-AUC) using topic-based splits to prevent topic memorization, highlighting POS tag frequencies, linking words, perplexity, and burstiness for cross-domain generalization.
5. **DrillBit AI Detection Whitepaper** *(PDF, 2026)*  
   Evaluates DrillBit's hybrid classifier (linguistic features, n-grams, deep learning) across 2.5 million academic samples, reporting 93% human accuracy, 83% AI accuracy (88% overall), and a 40–60% uncertainty zone where paraphrased and mixed-authorship texts cluster.
6. **AI, Academic Integrity, and Authentic Assessment: An Ethical Path Forward for Education** *(Anthology White Paper, PDF)*  
   Contrasts traditional similarity checkers with AI detectors, cites beta-test failures and bias against non-native English speakers and students with autism, and advocates shifting toward authentic assessment.
7. **Survey on Plagiarism Detection in Large Language Models: The Impact of ChatGPT and Gemini on Academic Integrity** *(arXiv / URL)*  
   Surveys plagiarism and AIGC detection paradigms (classifiers, zero-shot probability curvature, watermarking), commercial tools (Turnitin, iThenticate, CopyLeaks, GPTZero), evasion strategies, and institutional policy responses.

### B. Evasion Tactics & Watermarking (5 Sources)
8. **Agents Can Use Base Models to Evade AI Detection** *(arXiv:2609.31876, 2026)*  
   Introduces HALO, where a coding agent orchestrates a local 32B base LM (OLMo-2) to stitch unwatermarked continuations, dropping Pangram v4 detection from 77% to 24% and evading soft watermarking without the semantic drift of iterative paraphrasing.
9. **Benchmarking AI Text Detection (2025.genaidetect-1.4.pdf)** *(ACL Anthology, 2025)*  
   Tests detectors against newly released LLMs (e.g., GPT-4o, Command R+) and evasion tactics, showing that even deleting a random article, inserting random misspellings, or homoglyph/paraphrasing attacks can bypass existing detectors.
10. **AI Detectors and Watermarking: Can We Tell Human from AI? (Lecture by Oliver Steinbock)** *(YouTube, FSU 2026)*  
    Reviews Pangram v4, humanizer semantic artifacts, AI-translation false positives, EU AI Act Article 50 watermarking mandates, and institutional policy differences (e.g., UChicago vs. MIT/FSU).
11. **Catch the LLM if you Can: Watermarking LLMs** *(YouTube, PyCon DE & PyData 2026)*  
    Demonstrates Python implementations of KGW (green/red-list vocabulary biasing measured via z-score) and EXP (pseudo-random probability sampling) watermarking, plus robustness testing against paraphrasing and homoglyph attacks.

### C. Knowledge Base QA, RAG & GraphRAG Testing (6 Sources)
12. **Retrieval-augmented Generation Realized (appliedAI Whitepaper)** *(PDF, 2024)*  
    Details industrial RAG architectures, cold-start chunking and embedding validation without pre-existing datasets, and RAGAS evaluation metrics (faithfulness, context precision, context recall, answer correctness).
13. **Test Strategy and Framework for RAGs** *(Exactpro / URL)*  
    Adapts mission-critical financial Smart Order Router testing to non-deterministic RAG systems using black-box, white-box, and data-box techniques, retrieval/generation metrics, and concept drift monitoring.
14. **Benchmarking Large Language Models in Complex Question Answering Attribution using Knowledge Graphs (CAQA)** *(arXiv / URL)*  
    Introduces a KG-generated attribution benchmark classifying claims as supportive, insufficient, contradictory, or irrelevant, showing that standard LLMs struggle on nuanced attribution unless fine-tuned.
15. **When Facts Change: Probing LLMs on Evolving Knowledge with evolveQA** *(arXiv / URL)*  
    Exposes temporal knowledge conflicts: LLMs often store updated facts in parametric memory (succeeding on MCQs) yet fail to retrieve them in open-ended generation, defaulting to outdated answers.
16. **KG-LLM-Bench: A Scalable Benchmark for Evaluating LLM Reasoning on Textualized Knowledge Graphs** *(arXiv / URL)*  
    Evaluates LLM reasoning across five KG tasks and five textualization formats, showing that structured JSON and edge lists outperform verbose semantic web formats and that models rely on context over entity memorization.
17. **LLMs are lying to you | GraphRAG changes everything** *(YouTube, All Things Open / Neo4j)*  
    Compares vector-only RAG against GraphRAG + MCP, demonstrating how explicit entity relationships resolve multi-hop queries and improve accuracy and explainability.
18. **Making Your Knowledge Graph LLM-Ready: Quality Assessment and Design Strategies for GraphRAG** *(YouTube, Neo4j NODES)*  
    Covers debugging RAG/GraphRAG pipelines using Answer Correctness, Faithfulness, and Context Precision/Recall alongside six knowledge graph quality failure modes (inaccurate assertions, inconsistencies, ambiguity).

### D. Research Synthesis & Execution Plans (3 Sources)
19. **Research report: AI-written content, plagiarism, and knowledge base QA testing** *(Markdown)*  
    Curates 10 foundational academic papers and industry white papers spanning AI detection limits and RAG/KBQA evaluation.
20. **Research report: 2026 AI Detection, Evasion, and Knowledge Base QA Sources** *(Markdown)*  
    Curates 8 new 2026 papers and technical YouTube talks addressing ESL style confounds, agentic base-model evasion, watermarking, and GraphRAG quality.
21. **research-plan.md** *(Markdown)*  
    Defines a 4-track empirical plan to minimize ESL/neurodivergent false positives, catch humanized AI, calibrate knowledge-testing epistemic signals, and expand `dataset/samples.jsonl` to 100+ stratified samples.

---

## Part 2: Executive Note — How Plagiarism Software "Thought" Before AI vs. How It "Thinks" Now

### 1. Before AI: Deterministic Corpus Comparison ("Did You Copy Existing Text?")
Traditional anti-plagiarism tools (such as Turnitin, iThenticate, CopyLeaks, Grammarly, and PlagScan) were built for an era before generative AI. Their core logic was **deterministic string and similarity matching**:
* **Mechanism:** They compared a student's submission against massive indexed databases of existing web pages, academic papers, and prior student submissions (intra-corporal and extra-corporal detection).
* **Output & Evidence:** When a match occurred, the software highlighted the overlapping passage and pointed directly to the **exact source document** it came from. Educators had verifiable, binary evidence to review and assess the extent of copying.
* **Why AI Broke It:** Generative LLMs do not copy-paste from a single indexed source; they synthesize **novel, original text** token-by-token. Because the output matches no existing document in the database, traditional similarity checkers return 0% plagiarism.

### 2. Now (Checking for AI): Probabilistic Authorship & Statistical Inference ("Does This Look Machine-Generated?")
To detect AI-generated content, modern tools shifted from **retrieval/matching** to **probabilistic inference** across four main paradigms:
1. **Token-Statistics & Perplexity/Burstiness:** Tools measure token likelihood, token rank, entropy, **perplexity** (predictability/coherence), and **burstiness** (variation in sentence length and word repetition). AI prose tends to be statistically smoother and more predictable, whereas human writing is more "jumpy" and irregular.
2. **Zero-Shot Probability Curvature:** Methods like DetectGPT, Fast-DetectGPT, and Binoculars use a proxy language model to test whether small perturbations to a passage systematically lower its log-probability—a signature of machine generation—without needing labeled training data.
3. **Supervised AI Classifiers:** Modern commercial leaders (e.g., Pangram, DrillBit, GPTZero, RoBERTa/MAGE/RADAR) train deep learning and gradient-boosted ensembles on millions of human and AI texts, combining n-grams, syntactic/POS features, and semantic embeddings—and even reinforcement learning on hard edge cases—to output an **AI probability score**.
4. **Proactive Watermarking:** Techniques like KGW (biasing token selection toward a pseudo-random "green list" measured via z-score) and EXP embed hidden statistical signatures at generation time, driven by regulations like EU AI Act Article 50.

### 3. The Strategic Catch for Decision-Makers
Unlike traditional plagiarism software, **AI detectors never provide a smoking-gun source link—only a probability score**. Across the 2026 research, this creates three operational realities:
* **Style Confounds & ESL Bias:** Because detectors rely on surface smoothness, Academic Word List density, and token predictability, they frequently misclassify non-native English writers, neurodivergent students, and lightly edited/polished human manuscripts (flagging light AI editing at 38–80%).
* **Evasion Arms Race:** Simple paraphrasing, surface perturbations (misspellings, homoglyphs), commercial humanizers (<4% detection), and agentic base-model orchestration (HALO, dropping Pangram v4 from 77% to 24%) can defeat both classifiers and watermarks.
* **Best Practice:** Detector scores must be treated strictly as **probabilistic triage signals for human review** (e.g., using DrillBit's 20–60% uncertainty zone) paired with **authentic, process-oriented assessment**—never as standalone proof of misconduct.
