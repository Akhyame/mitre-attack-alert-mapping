# Results summary (partial reproducibility audit)

These values are transcribed from the project records. The Phase 4 tactic Macro Average Precision conventions have been reconciled against the executed notebook and saved evaluation summary; the remaining research metrics still require independent reproduction before publication.

## In-distribution

| Target | Metric | Value | Scope |
|---|---|---:|---|
| Technique | Top-1 accuracy | 47.59% | Test split |
| Technique | Top-5 accuracy | 68.34% | Test split |
| Technique | Macro-F1 | 17.45% | 298 eligible classes |
| Tactic | Micro-F1 | 83.36% | 14 tactic labels |

## Synthetic OOD

| Target | Metric | Value | Scope |
|---|---|---:|---|
| Technique | Top-1 accuracy | 12% | 50 synthetic alerts |
| Technique | Top-5 accuracy | 36% | 50 synthetic alerts |
| Technique | Macro-F1 | 6.34% | Union of 71 true/predicted labels |
| Tactic | Micro-F1 | 55.05% | 14 tactic labels |
| Tactic | Macro-F1 | 34.15% | 14 tactic labels |
| Tactic | Subset accuracy | 38% | 50 alerts |
| Tactic | Hamming loss | 7% | 50 × 14 decisions |
| Tactic | Macro average precision | 61.93% | 12 of 14 labels with at least one positive example |
| Tactic | Macro average precision | 53.08% | All 14 labels; the 2 labels with no positives contribute AP=0 |

## Interpretation cautions

- The OOD alerts are synthetic and represent a limited style/domain shift, not real SIEM traffic.
- Technique Macro-F1 depends on its label universe; the 6.34% value uses the union of 71 observed/predicted labels.
- The two deployed task models come from different checkpoints.
- Model scores are not calibrated confidence estimates.
- The two Macro Average Precision values use different averaging universes: 61.93% averages only the 12 labels with positive support; 53.08% averages all 14 labels, including two labels with no positive examples (AP=0). The executed notebook uses the latter convention, which triggers scikit-learn warnings for labels with no positives.
- This resolves the apparent Phase 4 AP discrepancy; it does not constitute an independent reproduction of every experiment metric.
- Reproduce all other metrics from original predictions/checkpoints before external publication.
