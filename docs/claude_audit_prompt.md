# Independent technical and scientific audit prompt

Review this repository as an independent reviewer of an academic cybersecurity / deep-learning project titled “Cartographie automatique des alertes vers MITRE ATT&CK”.

Do not assume the README claims are correct. Inspect the actual notebooks, source code, configuration, data documentation, and report artifacts available in the repository. If an artifact is missing, state that it cannot be verified; do not infer that it exists.

## Audit objectives

1. Verify the problem formulation and whether the implementation maps cybersecurity text to MITRE ATT&CK techniques and tactics as claimed.
2. Audit dataset provenance, licensing, preprocessing, label extraction, duplicate/conflict handling, group-aware splitting, and possible train/validation/test leakage.
3. Inspect BERT architecture, training loops, loss functions, class weighting, logit adjustment, prior estimation, threshold selection, checkpoint provenance, and reproducibility.
4. Verify that the technique and tactic models are treated as two separately trained full BERT checkpoints, not incorrectly described as one jointly selected model.
5. Recalculate metrics from saved predictions where possible. For every macro metric, identify the label universe and zero-division policy. Check Top-k implementation, thresholding, class order, and confusion/error analysis.
6. Audit the Phase 4 dataset: it contains 50 synthetic SIEM-style alerts. Assess whether its labels are supported by the alert text, distinguish taxonomy validity from event-level evidence, and assess the limits of this small synthetic domain-shift experiment. Do not call it real production SIEM data.
7. Inspect the Gradio application, preprocessing/inference consistency, checkpoint loading, device handling, input validation, output interpretation, whether displayed scores are incorrectly presented as calibrated confidence, and whether the application threshold matches the validation-selected threshold for the loaded tactic checkpoint.
8. Assess reproducibility, dependency pinning, paths, documentation, references, security hygiene, and academic presentation.

## Known project notes to verify

- Prepared dataset: 12,999 examples; train/validation/test = 9,008 / 1,976 / 2,015; 529 technique classes; 14 tactic classes.
- Backbone: bert-base-uncased, max_length 256.
- Technique checkpoint: Weighted CrossEntropy + logit adjustment, alpha 0.63, priors reconstructed from training data.
- Tactic checkpoint: Baseline BCE. In-distribution threshold 0.32 was selected on validation and gives test Micro-F1 83.36%; Phase 4 OOD evaluation uses threshold 0.50; the Phase 5 demo was corrected to 0.32 on 2026-12-11.
- The final demo loads two separate complete BERT checkpoints.
- In-distribution reported: technique Top-1 47.59%, Top-5 68.34%, Macro-F1 17.45% over 298 eligible classes; tactic Micro-F1 83.36%.
- Synthetic OOD reported: technique Top-1 12%, Top-5 36%, Macro-F1 6.34% over the union of 71 labels; tactic Micro-F1 55.05%, Macro-F1 34.15%, subset accuracy 38%, Hamming loss 7%.
- A taxonomy audit reported 50 valid technique IDs and zero confirmed Technique–Tactic association errors, while eight alerts had weak or ambiguous textual evidence. The audit copy was not checksum-verified against the Drive copy.

## Required output format

For each finding, provide:
- Severity: Critical / High / Medium / Low / Suggestion.
- Type: Confirmed error / Risk requiring verification / Improvement suggestion.
- Exact file and cell/line reference.
- Evidence and why it matters.
- Concrete recommended correction.
- Whether correction changes results or only documentation/reproducibility.

Then provide:
A. Executive verdict: ready / ready after corrections / not ready.
B. Blocking issues before final submission.
C. Non-blocking improvements.
D. Claims that must be softened or removed.
E. Missing evidence/artifacts needed to complete the audit.
F. A prioritized correction plan.

Do not rewrite the whole project. Do not recommend retraining unless a concrete methodological or implementation error justifies it. Separate proven defects from preferences. Do not fabricate evidence or citations.