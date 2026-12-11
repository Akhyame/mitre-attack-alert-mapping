# Methodology notes

## Task

Map cybersecurity text to MITRE ATT&CK Enterprise techniques and tactics. The task has two prediction targets: technique classification (529 labels) and tactic classification (14 labels).

## Data preparation

The project used the Hugging Face dataset `sarahwei/cyber_MITRE_CTI_dataset_v15`. The prepared dataset contained 12,999 examples. A group-aware split based on normalized question text produced 9,008 training, 1,976 validation, and 2,015 test examples.

## Modeling

The selected backbone was `bert-base-uncased`, with maximum token length 256. Experiments compared Baseline BCE, Weighted BCE, and Weighted CrossEntropy.

The best technique result used a Weighted CrossEntropy checkpoint with logit adjustment (alpha 0.63). The best tactic result used a separate Baseline BCE checkpoint. The application loads two independently trained full BERT models; do not describe them as one shared jointly selected model.

## Evaluation

In-distribution results were computed on the held-out test split. Phase 4 used 50 synthetic SIEM-style alerts as an exploratory domain/style-shift evaluation. This does not establish performance on real operational SIEM/EDR telemetry.

## Audit limitations

A taxonomy audit against MITRE ATT&CK Enterprise v15.0 reported no confirmed technique–tactic association errors across the 50 alerts, while identifying eight alerts with weak or ambiguous textual evidence. The local audit copy was not checksum-verified against the Drive copy. Taxonomy validity does not prove that every mapped tactic occurred in an individual alert.
