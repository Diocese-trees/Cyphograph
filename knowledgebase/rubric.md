# Forensic Scoring Rubric (0–100 Scale)

## 1. Dimension Weights
| Dimension | Max Points | Primary Evidence |
| :--- | :---: | :--- |
| **1. Lexical & Phraseological** | 20 | High-weight AI-isms, contrastive reframing (*"not just X, but Y"*), register whiplash |
| **2. Syntactic & Rhythm** | 15 | Low burstiness (`CV < 0.35`), uniform sentence cadence, repetitive clause openings |
| **3. Structural & Rhetorical** | 20 | Throat-clearing openers, symmetrical 3-item triads, neat-bow conclusions |
| **4. Epistemic & Knowledge-Testing** | 25 | Encyclopedic smoothness vs. asymmetric mastery, generic vs. concrete mechanisms |
| **5. Citation & Source Forensics** | 10 | *(If sources provided)* Claim-to-source drift, generic *"studies show"* placeholders |
| **6. Human-Noise & Imperfection** | 10 | Absence of natural self-correction, sterile perfection, or surface typos over AI skeleton |

## 2. Verdict Bands
- **0–20 (Likely Human):** Natural asymmetric depth, organic burstiness, minimal/no AI structural templates.
- **21–45 (Mixed / Light AI-Assisted):** Likely human core with grammar polish, outline assistance, or isolated AI phrasing.
- **46–75 (Likely AI-Assisted / Humanized):** Clear AI macro-structure or epistemic flatness, even if surface words/contractions are humanized.
- **76–100 (Likely AI-Generated):** Converging evidence across 3+ dimensions with low burstiness and textbook-smooth synthesis.

## 3. Mandatory Guardrails
1. **Short-Text Cap (`< 120` words):** Cap confidence at **Low**; never issue a high-confidence misconduct flag.
2. **ESL / Formal-Register Rule:** Never score `> 50` based solely on formal transitions (*Furthermore, In conclusion*) or low TTR. Require **Epistemic Flatness** + **Structural Symmetry**.
3. **Actionability:** Any score `>= 46` should be paired with **2 targeted oral follow-up questions** on specific claims in the submission.
