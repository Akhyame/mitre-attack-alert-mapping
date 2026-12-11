# Phase 5 notebook — audit and execution record

Date: 2026-12-11  
Repository: `Akhyame/mitre-attack-alert-mapping`, branch `main`.

## Current canonical notebook

- `notebooks/05_Phase5_Demo_Application.ipynb` is the only Phase 5 notebook in the main workflow.
- It contains 17 cells: 9 Markdown and 8 code.
- It loads two separately trained BERT checkpoints: Weighted CrossEntropy + logit adjustment for technique ranking, and Baseline BCE for tactic prediction.
- It reconstructs technique priors from the training partition only, using Laplace smoothing.
- It validates output shapes of 529 technique scores and 14 tactic scores.
- It launches a local Gradio demonstration; it is not a SIEM integration.

## Threshold consistency finding and correction

The Phase 3 notebook selects the tactic threshold on the validation partition for the Baseline BCE checkpoint:

- Validation-selected threshold: **0.32**.
- Held-out test Micro-F1 at that threshold: **0.8336 (83.36%)**.

The original Phase 5 notebook used threshold **0.50** for the same Baseline BCE tactic checkpoint. That meant the demo did not use the threshold associated with the reported 83.36% in-distribution result.

**Correction committed on 2026-12-11:** the canonical Phase 5 notebook now uses `TACTIC_THRESHOLD = 0.32`, and its Markdown/UI note identifies this as the validation-selected threshold. Phase 4's separate OOD evaluation remains at threshold 0.50 to preserve its documented evaluation convention. The two thresholds must not be conflated.

This configuration correction has not yet been re-executed in Colab after the edit. The previous user-reported successful run was with threshold 0.50; a fresh smoke test is required to verify the updated UI output.

## Technique output interpretation

The Phase 2 dataset contains one technique label per row, and the selected technique model is trained with CrossEntropy as a single-label classifier. The app returns a Top-5 ranking of candidate techniques. It does **not** establish that all five techniques occurred in the alert, and it is not a multi-label technique detector. The displayed scores are softmax ranking scores after logit adjustment; they are not calibrated confidence probabilities.

## User-reported Colab execution before the threshold correction

The user executed the cleaned notebook in Colab on 2026-12-11 and reported:
- successful loading of both checkpoints;
- mappings of 529 techniques and 14 tactics;
- output shapes `(1, 529)` and `(1, 14)`;
- successful inference smoke tests;
- Gradio 6.33.0 interface launched and tested.

This evidence predates the threshold correction described above. It demonstrates the earlier notebook version's technical smoke test, not independent reproduction of the research metrics.

## Historical notebook removed from main

The former root-level `Phase5_Demo_Application.ipynb` was inspected and removed from the main branch on 2026-12-11. It contained 29 code-only cells, Google Drive API operations capable of moving a notebook, and a hard-coded Google Drive file identifier. The canonical clean notebook replaces it. The old version remains accessible through Git history, not the main file tree.

## Remaining limitations

- The clean notebook depends on files in the user's Google Drive path; the dataset and checkpoints are not committed to GitHub.
- No clean-room Colab execution has been independently performed after the threshold correction.
- The smoke tests are not ground-truth accuracy evaluations.
- Model scores are not calibrated confidence estimates.
- Phase 4 OOD performance is weak and is based on 50 synthetic alerts, not real SIEM telemetry.
