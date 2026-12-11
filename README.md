# Automatic Mapping of Security Alerts to MITRE ATT&CK

Academic project: **Cartographie automatique des alertes vers MITRE ATT&CK**.

## Objective

Explore automatic mapping of cybersecurity text (CTI-style descriptions and SIEM-style alerts) to MITRE ATT&CK Enterprise techniques and tactics using transformer-based text classification.

## Current experimental setup

- Dataset used during development: `sarahwei/cyber_MITRE_CTI_dataset_v15` (Hugging Face).
- Prepared dataset: 12,999 examples; group-aware train/validation/test split (9,008 / 1,976 / 2,015).
- Label space: 529 technique classes and 14 tactic classes.
- Backbone: `bert-base-uncased`, maximum sequence length 256.
- Technique model selected during experiments: Weighted CrossEntropy with logit adjustment (alpha = 0.63).
- Tactic model selected during experiments: baseline BCE.
- The final demo loads **two separately trained full BERT checkpoints**. They are not two heads from one jointly selected checkpoint.

## Reported evaluation (to be independently rechecked)

### In-distribution test
- Technique Top-1 accuracy: 47.59%.
- Technique Top-5 accuracy: 68.34%.
- Technique Macro-F1: 17.45% over 298 eligible classes.
- Tactic Micro-F1: 83.36%.

### Synthetic out-of-distribution evaluation
A set of 50 synthetic SIEM-style alerts was used. It is a style/domain-shift experiment, not a benchmark of real production SIEM data.
- Technique Top-1 accuracy: 12%.
- Technique Top-5 accuracy: 36%.
- Technique Macro-F1: 6.34% over the union of 71 observed/predicted labels.
- Tactic Micro-F1: 55.05%.
- Tactic Macro-F1: 34.15%.
- Tactic subset accuracy: 38%.
- Tactic Hamming loss: 7%.

An independent taxonomy audit reported 50 valid technique IDs and no confirmed Technique–Tactic association errors; eight alerts were flagged for weak or ambiguous textual evidence. The audit copy was not checksum-verified against the Drive copy.

## Repository status

This repository has just been initialized. Notebooks, source code, tests, and data artifacts have **not yet been added or independently checked**. The figures above are project notes and must be reproduced from the original notebooks before being treated as verified release results.

## Planned structure

- `notebooks/`: cleaned, reproducible phase notebooks.
- `src/`: reusable model, preprocessing, evaluation, and application code.
- `configs/`: non-secret example configuration.
- `tests/`: lightweight validation tests.
- `docs/`: methodology, results, limitations, and audit notes.
- `data/`: documentation only by default; datasets are excluded unless redistribution rights are verified.

## Safety and data policy

- Never commit model checkpoints (`.pt`, `.pth`, `.ckpt`), credentials, API tokens, private keys, or personal data.
- Do not commit the full CTI dataset until its license and redistribution terms have been checked.
- Synthetic alert CSVs remain excluded by default until reviewed and explicitly selected.
- Remove notebook outputs that expose secrets, private paths, or unrelated personal information.
- Keep the repository private during audit preparation.

## Reproducibility

The exact dependency versions, notebook execution order, data acquisition instructions, and checkpoint provenance still need to be documented from the original Colab notebooks. Do not assume the current README alone is sufficient to reproduce the experiments.

## Project status

Phases 1–5 have been implemented in the working project. The next milestone is repository population and technical/scientific review, followed by justified corrections and final report validation.
