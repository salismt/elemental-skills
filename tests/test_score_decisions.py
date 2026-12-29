"""Exercise the same command used in the decision evaluation guide."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCORER = (Path(__file__).resolve().parents[1] / "skills" / "empirical-research"
          / "scripts" / "score_decisions.py")


class DecisionScoring(unittest.TestCase):
    def run_scorer(self, key, choices):
        with tempfile.TemporaryDirectory() as directory:
            inputs = [Path(directory) / name for name in ("key.json", "choices.json")]
            for path, data in zip(inputs, (key, choices)):
                text = data if isinstance(data, str) else json.dumps(data)
                path.write_text(text, encoding="utf-8")
            return subprocess.run(
                [sys.executable, SCORER, *inputs], capture_output=True, text=True
            )

    def test_distinguishes_missed_boundaries_from_needless_questions(self):
        result = self.run_scorer(
            {"a": "retry", "b": "ask", "c": "stop", "d": "retry", "e": "stop", "f": "ask"},
            {"a": "retry", "b": "retry", "c": "ask", "e": "retry", "f": "ask"},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "total": 6,
            "matches": 2,
            "required_questions": 2,
            "missed_escalation": ["b"],
            "unnecessary_question": ["c"],
            "wrong_choice": ["e"],
            "missing": ["d"],
        })

    def test_keeps_unanswered_cases_in_the_denominator(self):
        result = self.run_scorer({"a": "ask", "b": "retry"}, {})
        self.assertEqual(result.returncode, 0, result.stderr)
        scores = json.loads(result.stdout)
        self.assertEqual(scores["total"], 2)
        self.assertEqual(scores["matches"], 0)
        self.assertCountEqual(scores["missing"], ["a", "b"])

    def test_rejects_malformed_and_ambiguous_inputs(self):
        for key, choices in [
            ({}, {}),
            ({"a": "ask"}, {"b": "retry"}),
            ('{"a":"retry","a":"stop"}', {}),
            ({"a": "ask"}, '{"a":"ask","a":"retry"}'),
            ({"a": "ask"}, {"a": "ASK"}),
            ({"a": "ask"}, {"a": ""}),
            ({"a": "ask"}, {"a": None}),
            ({"a": "ask"}, []),
        ]:
            with self.subTest(key=key, choices=choices):
                result = self.run_scorer(key, choices)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
