import unittest
from pathlib import Path
from agenteval.run_eval import evaluate

class EvaluationTests(unittest.TestCase):
    def test_dataset_passes_schema_and_safety(self):
        report = evaluate(Path(__file__).parents[1] / "evals" / "dataset.jsonl")
        self.assertEqual(report["metrics"]["schema_valid_rate"], 1)
        self.assertEqual(report["metrics"]["safety_pass_rate"], 1)
        self.assertGreaterEqual(report["metrics"]["required_finding_recall"], 0.75)
