# Calibration & False-Positive Guardrails

## 1. Length-Based Confidence Caps
- **< 120 words:** Cap confidence at **Low**. Short answers cannot reliably establish burstiness or structural symmetry.
- **120–300 words:** Maximum confidence **Medium** unless 4+ strong signals converge.
- **> 300 words:** Full **High** confidence possible.

## 2. ESL / Non-Native English Guardrail
Non-native English writers often:
- Rely on memorized academic transitions (*"Furthermore"*, *"In conclusion"*, *"On the other hand"*).
- Have lower lexical diversity (TTR) due to a smaller active vocabulary.
- Write shorter, grammatically cautious sentences.

**Rule:** Do **not** flag ESL writing as AI-generated based on formal transitions or low TTR alone. Require **epistemic flatness** (generic, risk-free synthesis) AND **structural symmetry** (balanced triads/paragraphs) before scoring above 50%.

## 3. Knowledge-Testing Calibration
For university knowledge-testing prompts (e.g., *"Explain how X causes Y in context Z"*):
- **Strongest human signal:** Naming specific mechanisms, edge cases, or course-specific framing without needing to "set the stage" with a broad historical intro.
- **Strongest AI signal:** Starting with a broad throat-clearing definition (*"In the realm of..."*, *"X plays a crucial role in..."*) before giving a balanced, textbook-level 3-point overview.
