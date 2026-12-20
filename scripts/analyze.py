"""Quantitative stylometric and pattern analyzer for AI-content detection."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
BANNED_PHRASES_PATH = ROOT_DIR / "patterns" / "banned-phrases.json"
STRUCTURAL_SIGS_PATH = ROOT_DIR / "patterns" / "structural-signatures.json"


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]


def tokenize_words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def compute_burstiness(sentence_lengths: list[int]) -> float:
    """Coefficient of variation (std / mean) of sentence word counts."""
    if len(sentence_lengths) < 2:
        return 0.0
    mean = sum(sentence_lengths) / len(sentence_lengths)
    if mean == 0:
        return 0.0
    variance = sum((x - mean) ** 2 for x in sentence_lengths) / len(sentence_lengths)
    return math.sqrt(variance) / mean


def analyze_text(text: str) -> dict[str, Any]:
    """Run stylometric and pattern-based analysis on input text."""
    banned = load_json(BANNED_PHRASES_PATH)
    structural = load_json(STRUCTURAL_SIGS_PATH)

    words = tokenize_words(text)
    word_count = len(words)
    sentences = split_sentences(text)
    sentence_lengths = [len(tokenize_words(s)) for s in sentences]
    burstiness_cv = round(compute_burstiness(sentence_lengths), 3)
    ttr = round(len(set(words)) / word_count, 3) if word_count else 0.0

    lower_text = text.lower()
    high_hits = [p for p in banned["high_weight_phrases"] if p in lower_text]
    med_hits = [p for p in banned["medium_weight_phrases"] if p in lower_text]

    contrastive_hits: list[str] = []
    for pat in banned["contrastive_reframing_patterns"]:
        contrastive_hits.extend(re.findall(pat, lower_text))

    structural_hits: dict[str, list[str]] = {}
    for category, patterns in structural["structural_regexes"].items():
        matches: list[str] = []
        for pat in patterns:
            matches.extend(re.findall(pat, text, flags=re.IGNORECASE | re.MULTILINE))
        if matches:
            structural_hits[category] = matches

    em_dashes = text.count("—") + text.count("--")
    em_dash_per_100 = round((em_dashes / word_count) * 100, 2) if word_count else 0.0

    # Heuristic scoring (0-100)
    score = 15
    score += len(high_hits) * 18
    score += len(med_hits) * 6
    score += len(contrastive_hits) * 12
    score += sum(len(v) for v in structural_hits.values()) * 14

    thresholds = structural["thresholds"]
    if len(sentences) >= 3 and burstiness_cv < thresholds["burstiness_cv_low_ai"]:
        score += 12
    if em_dashes >= 2 and em_dash_per_100 > thresholds["em_dash_per_100_words_high"]:
        score += 6

    score = max(0, min(100, score))

    if word_count < thresholds["min_words_for_medium_confidence"]:
        confidence = "Low"
    elif word_count < thresholds["min_words_for_high_confidence"]:
        confidence = "Medium"
    else:
        confidence = "High"

    if score <= 20:
        band = "Likely Human"
    elif score <= 45:
        band = "Mixed / Light AI-Assisted"
    elif score <= 75:
        band = "Likely AI-Assisted / Humanized"
    else:
        band = "Likely AI-Generated"

    return {
        "word_count": word_count,
        "sentence_count": len(sentences),
        "burstiness_cv": burstiness_cv,
        "type_token_ratio": ttr,
        "em_dash_per_100_words": em_dash_per_100,
        "high_weight_phrase_hits": high_hits,
        "medium_weight_phrase_hits": med_hits,
        "contrastive_reframing_hits": contrastive_hits,
        "structural_hits": structural_hits,
        "heuristic_score": score,
        "verdict_band": band,
        "confidence": confidence,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze text for AI-generated patterns.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", type=Path, help="Path to a text file to analyze.")
    group.add_argument("--text", type=str, help="Raw text string to analyze.")
    args = parser.parse_args()

    text = args.file.read_text(encoding="utf-8") if args.file else args.text
    result = analyze_text(text)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
