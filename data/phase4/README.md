# Phase 4 — Out-of-Distribution Evaluation

This folder contains the synthetic SIEM alerts and evaluation outputs used in Phase 4.

Files:
- `phase4_ood_siem_alerts_50.csv`
- `phase4_technique_predictions.csv`
- `phase4_tactic_probabilities.csv`
- `phase4_error_analysis.csv`
- `phase4_final_evaluation_summary.txt`

The evaluation uses 50 synthetic SIEM alerts. These results are exploratory and should not be interpreted as validation on real-world SIEM data.

## Macro Average Precision convention

Two values are reported because they use different label universes:
- **61.93%**: macro average over the 12 tactic labels with at least one positive example.
- **53.08%**: macro average over all 14 tactic labels; the two labels with no positive examples contribute AP=0 under scikit-learn's macro averaging.

The executed Phase 4 notebook reports the second convention. Both are valid when their averaging scope is stated explicitly. The artifact consistency test is in `tests/test_phase4_artifacts.py`.
