# Results summary (pending reproducibility audit)

These values are transcribed from the project records and must be rechecked against the original notebooks and saved predictions before publication.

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

## Interpretation cautions

- The OOD alerts are synthetic and represent a limited style/domain shift, not real SIEM traffic.
- Technique Macro-F1 depends on its label universe; the 6.34% value uses the union of 71 observed/predicted labels.
- The two deployed task models come from different checkpoints.
- Model scores are not calibrated confidence estimates.
- Reproduce all metrics from saved predictions before external publication.
