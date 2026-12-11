# Phase 4 — Metric clarification and artifact audit

Date: 2026-12-11

## Finding

The saved Phase 4 summary reported a tactic Macro Average Precision (AP) of 61.93%, while the executed reconstructed notebook displayed 53.08%. These values are not contradictory: they average over different label sets.

- The saved probability matrix contains 14 tactic labels.
- Only 12 labels have at least one positive ground-truth example in the 50-alert evaluation set.
- The executed notebook calls `average_precision_score(y_true, y_prob, average="macro")`, which averages over all 14 labels. Scikit-learn assigns AP=0 to labels with no positive examples (and emits a warning), yielding 53.08%.
- The 61.93% figure is the mean AP over only the 12 labels with positive support.

The relationship is consistent with the reported rounded values: 53.08% × 14 / 12 ≈ 61.93%.

## Reporting decision

Report both values with their scopes:
- 61.93% — macro AP over 12 labels with positive support.
- 53.08% — macro AP over all 14 labels, including two zero-positive labels.

Do not present either value without its averaging scope.

## Automated checks

`tests/test_phase4_artifacts.py` checks:
- 50 unique alert IDs and row alignment across all Phase 4 CSV artifacts;
- Top-1 and Top-5 technique accuracy from the saved predictions;
- tactic micro-F1, subset accuracy, and Hamming loss at threshold 0.5;
- 12 positive-support and 2 zero-positive tactic labels;
- both Macro Average Precision conventions.

Run with `python -m unittest discover -s tests -v` from the repository root.

## Scope and limitations

This is an artifact-level consistency audit. It does not reproduce the original model inference, training, or the full Phase 2/3 experiments. The 50 OOD alerts are synthetic, not real SIEM telemetry.

## Analyse de sensibilité du seuil tactique (descriptive)

Le recalcul des probabilités Phase 4 sauvegardées au seuil 0,32 donne Micro-F1 62,99 %, précision micro 64,52 %, rappel micro 61,54 %, subset accuracy 46 % et Hamming loss 6,71 %. Le seuil officiel de l'évaluation OOD reste 0,50 (Micro-F1 55,05 %). Le seuil 0,32 provient de la validation in-distribution Phase 3 ; ce recalcul OOD est une analyse de sensibilité seulement, sans optimisation sur le test OOD.
