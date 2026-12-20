"""Benchmark and unit tests for the AI content analyzer."""

import json
import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "scripts"))

from analyze import analyze_text  # noqa: E402


class TestAnalyzerBenchmark(unittest.TestCase):
    def test_samples_separation(self) -> None:
        samples_path = ROOT_DIR / "dataset" / "samples.jsonl"
        samples = [
            json.loads(line)
            for line in samples_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]

        human_scores = []
        ai_scores = []
        for sample in samples:
            result = analyze_text(sample["text"])
            if sample["label"] == "human":
                human_scores.append(result["heuristic_score"])
            else:
                ai_scores.append(result["heuristic_score"])

        self.assertTrue(human_scores, "Expected human samples")
        self.assertTrue(ai_scores, "Expected AI/humanized samples")
        self.assertLess(
            max(human_scores),
            min(ai_scores),
            f"Expected human scores {human_scores} < AI scores {ai_scores}",
        )


if __name__ == "__main__":
    unittest.main()
