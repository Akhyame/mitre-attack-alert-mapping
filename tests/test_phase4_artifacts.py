"""Integrity checks for the committed Phase 4 evaluation artifacts.

Run from the repository root with:
    python -m unittest discover -s tests -v
"""
import ast
import warnings
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    hamming_loss,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "phase4"


class Phase4ArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.alerts = pd.read_csv(DATA / "phase4_ood_siem_alerts_50.csv")
        cls.tech = pd.read_csv(DATA / "phase4_technique_predictions.csv")
        cls.tactic = pd.read_csv(DATA / "phase4_tactic_probabilities.csv")
        cls.errors = pd.read_csv(DATA / "phase4_error_analysis.csv")

    def test_artifact_rows_and_ids_are_aligned(self):
        self.assertEqual(len(self.alerts), 50)
        self.assertEqual(len(self.tech), 50)
        self.assertEqual(len(self.tactic), 50)
        self.assertEqual(len(self.errors), 50)
        self.assertEqual(self.alerts["alert_id"].nunique(), 50)
        expected = self.alerts["alert_id"].tolist()
        self.assertEqual(self.tech["alert_id"].tolist(), expected)
        self.assertEqual(self.tactic["alert_id"].tolist(), expected)
        self.assertEqual(self.errors["alert_id"].tolist(), expected)

    def test_technique_metrics_match_saved_predictions(self):
        top5 = self.tech["top5_techniques"].apply(ast.literal_eval)
        top1_accuracy = accuracy_score(
            self.tech["true_technique"], self.tech["predicted_technique"]
        )
        top5_accuracy = np.mean([
            truth in candidates
            for truth, candidates in zip(self.tech["true_technique"], top5)
        ])
        self.assertAlmostEqual(top1_accuracy, 0.12, places=8)
        self.assertAlmostEqual(top5_accuracy, 0.36, places=8)

    def test_tactic_metrics_and_average_precision_scopes(self):
        prob_cols = [c for c in self.tactic.columns if c.startswith("prob_")]
        labels = [c.removeprefix("prob_") for c in prob_cols]
        y_prob = self.tactic[prob_cols].to_numpy(dtype=float)
        y_true = np.asarray([
            [label in ast.literal_eval(value) for label in labels]
            for value in self.tactic["true_tactics"]
        ], dtype=int)
        y_pred = (y_prob >= 0.5).astype(int)

        self.assertTrue(np.isfinite(y_prob).all())
        self.assertTrue(((y_prob >= 0) & (y_prob <= 1)).all())
        self.assertAlmostEqual(f1_score(y_true, y_pred, average="micro"), 0.5504587155963303, places=8)
        self.assertAlmostEqual(accuracy_score(y_true, y_pred), 0.38, places=8)
        self.assertAlmostEqual(hamming_loss(y_true, y_pred), 0.07, places=8)

        positive_support = y_true.sum(axis=0) > 0
        self.assertEqual(int(positive_support.sum()), 12)
        self.assertEqual(int((~positive_support).sum()), 2)

        ap_per_label = []
        for index in range(y_true.shape[1]):
            if positive_support[index]:
                ap_per_label.append(average_precision_score(y_true[:, index], y_prob[:, index]))
        ap_positive_only = float(np.mean(ap_per_label))

        # scikit-learn's macro average over all labels assigns AP=0 to
        # labels with no positive examples (and emits a warning).
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            ap_all_labels = float(average_precision_score(y_true, y_prob, average="macro"))

        self.assertAlmostEqual(ap_positive_only, 0.6193, places=4)
        self.assertAlmostEqual(ap_all_labels, 0.5308, places=4)


if __name__ == "__main__":
    unittest.main()
