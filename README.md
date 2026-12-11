# Automatic Mapping of Security Alerts to MITRE ATT&CK

Academic project: **Cartographie automatique des alertes vers MITRE ATT&CK**.

## Objective

Explore automatic mapping of cybersecurity text (CTI-style descriptions and SIEM-style alerts) to MITRE ATT&CK Enterprise techniques and tactics using transformer-based text classification.

## Experimental setup

- Dataset used during development: `sarahwei/cyber_MITRE_CTI_dataset_v15` (Hugging Face).
- Prepared dataset: 12,999 examples; group-aware train/validation/test split (9,008 / 1,976 / 2,015).
- Label space: 529 technique classes and 14 tactic classes.
- Backbone: `bert-base-uncased`, maximum sequence length 256.
- Technique model: Weighted CrossEntropy with logit adjustment (alpha = 0.63).
- Tactic model: baseline BCE.
- The demo loads **two separately trained full BERT checkpoints**. They are not two heads from one jointly selected checkpoint.

## Reported evaluation — pending independent reproduction

### In-distribution test

- Technique Top-1 accuracy: 47.59%.
- Technique Top-5 accuracy: 68.34%.
- Technique Macro-F1: 17.45% over 298 eligible classes.
- Tactic Micro-F1: 83.36%.

### Synthetic out-of-distribution evaluation

A set of 50 synthetic SIEM-style alerts was used. This is a limited style/domain-shift experiment, not a benchmark of real production SIEM data.

- Technique Top-1 accuracy: 12%.
- Technique Top-5 accuracy: 36%.
- Technique Macro-F1: 6.34% over the union of 71 observed/predicted labels.
- Tactic Micro-F1: 55.05%.
- Tactic Macro-F1: 34.15%.
- Tactic subset accuracy: 38%.
- Tactic Hamming loss: 7%.

An independent taxonomy audit reported 50 valid technique IDs and no confirmed Technique–Tactic association errors; eight alerts were flagged for weak or ambiguous textual evidence. The audit copy was not checksum-verified against the Drive copy.

## Repository contents and current status

- `Phase5_Demo_Application.ipynb`: original Phase 5 notebook, preserved as historical project material. It contains 29 code cells. On 2026-12-11, all 37 saved outputs were removed from the GitHub copy and execution counts reset; the source cells were preserved. Hidden-runtime dependencies and Drive-specific diagnostics in source still require review.
- `notebooks/Phase5_Demo_Application_Clean.ipynb`: cleaned Phase 5 application notebook. The user reports executing it in a Colab runtime on 2026-12-11: Drive/GPU setup, checkpoint loading, dataset/prior reconstruction, output-shape checks, alert inference, Gradio launch, and a UI prediction test all completed. The notebook committed to GitHub has no saved execution outputs, so this runtime test is user-reported evidence rather than an independently replayable run.
- `docs/phase5_notebook_audit.md`: static findings on the original notebook and the subsequent clean-notebook test record.
- `src/` and `tests/`: documentation placeholders only; reusable source modules and automated tests have not yet been added.
- Dataset files and model checkpoints are intentionally not committed.

The reported research metrics remain pending independent reproduction from saved predictions and original experiment artifacts.

## Planned structure

- `notebooks/`: cleaned, documented phase notebooks.
- `src/`: reusable model, preprocessing, evaluation, and application code (not yet implemented).
- `configs/`: non-secret example configuration.
- `tests/`: lightweight validation tests (not yet implemented).
- `docs/`: methodology, results, limitations, and audit notes.
- `data/`: documentation only by default; datasets are excluded unless redistribution rights are verified.

## Safety and data policy

- Never commit model checkpoints (`.pt`, `.pth`, `.ckpt`), credentials, API tokens, private keys, or personal data.
- Do not commit the full CTI dataset until its license and redistribution terms have been checked.
- Synthetic alert CSVs remain excluded by default until reviewed and explicitly selected.
- [x] Remove all 37 saved outputs from the root original notebook on GitHub; execution counts reset (2026-12-11). Source-level Drive paths and assumptions still require review.
- The GitHub copy of the original notebook no longer contains saved outputs. The removed Drive identifiers were account-specific metadata, not authentication tokens.

## Reproducibility

The clean Phase 5 notebook was tested in the user's Colab session, but a fully independent fresh-runtime replay has not been performed by the reviewer. Exact dependency versions, dataset/checkpoint provenance, and reproduction of the research metrics still need to be documented and checked against the original experiment artifacts.

## Project status

Phases 1–5 have been implemented in the working project. The Phase 5 demo has passed a user-reported Colab execution and UI smoke test. The repository still needs public-release hygiene, reproducibility evidence for the research metrics, dependency pinning, source/test implementation, and independent technical/scientific review before final submission.
