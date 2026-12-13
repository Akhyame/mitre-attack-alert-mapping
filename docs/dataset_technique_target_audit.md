# Dataset and Technique-Target Audit — Phase 2 / Phase 3

**Audit date:** 2026-12-11  
**Scope:** Review of the existing Phase 2 dataset audit and Phase 3 technique-target construction.  
**Status:** Diagnostic review only. No dataset, checkpoint, or training code was modified.

## 1. Confirmed dataset findings

The saved Phase 2 audit notebook reports:

- 12,915 normalized question groups.
- 70 groups associated with more than one technique.
- Those groups contain 154 rows (1.185% of the 12,999-row dataset).
- The 70 groups comprise 63 groups with 2 techniques, 3 with 3, 1 with 4, and 3 with 5.
- 1,781 groups contain more than one tactic.
- No rows were missing technique or tactic labels in the saved audit output.

These counts describe repeated normalized question text with differing technique annotations. They do not, by themselves, prove annotation mistakes. A description may legitimately cover multiple techniques.

## 2. How Phase 3 currently constructs technique targets

The Phase 3 notebook creates a technique_label by requiring each individual row's technique_ids field to contain exactly one technique. It maps that single label to one class index (technique_class_id) and trains the final technique head with weighted CrossEntropyLoss.

For a normalized question group that occurs in multiple rows with different technique labels, the same normalized input text can therefore appear in separate training examples with different single-class targets. The group-aware split prevents the same normalized group from leaking across train/validation/test, but it does not resolve the conflicting targets within a partition.

This is a modelling limitation for a task where one alert or description may express multiple techniques. It can create contradictory supervision for identical or near-identical text. It is not sufficient evidence to conclude that all such rows are wrongly annotated.

## 3. Important distinction

- Multi-label tactics: already represented with multi-hot targets and trained using BCE.
- Final technique ranking: represented as one class per row and trained using weighted CrossEntropy; Top-5 is a ranking of candidate classes.
- Potential mismatch: the source annotations and some repeated descriptions can represent multiple techniques, while the final technique objective assumes one ground-truth technique per row.

## 4. Recommended next experiment (not yet performed)

Before retraining, create a separate, reproducible experiment branch or notebook that:

1. Groups rows by normalized_question within each existing partition.
2. Aggregates all distinct technique IDs for each normalized question into a multi-hot target.
3. Verifies that grouping does not cross train/validation/test boundaries.
4. Compares the current single-label baseline with a multi-label technique head using BCE or an appropriately weighted variant.
5. Selects thresholds using validation only and evaluates once on the unchanged test split.
6. Reports Top-K ranking metrics alongside multi-label micro/macro precision, recall, and F1.
7. Reviews representative multi-technique examples manually before treating their aggregated labels as ground truth.

Do not replace the current checkpoint unless the new approach produces a reliable improvement on the same held-out test set and the evaluation protocol is documented.

## 5. Conclusion

A credible improvement path has been identified: test whether aggregating repeated normalized descriptions into multi-technique targets better matches the annotation structure. This remains a hypothesis to evaluate, not a proven fix. The existing model and reported metrics remain the baseline.

## 6. Phase 3 execution-output verification

The saved execution outputs confirm that the single-label extraction completed successfully:

- 529 unique technique labels and 529 mapped class indices.
- The extraction function rejects any individual row containing other than exactly one technique; no exception occurred in the saved run.
- The 70 multi-technique groups arise across repeated rows sharing the same normalized question, not from multi-label values inside an individual row.
- The 154 rows are distributed as 110 train, 24 validation, and 20 test rows.

Therefore, the precise issue is **repeated identical normalized input with different single-label targets**, rather than the CE pipeline silently discarding extra labels from a multi-label row. The group-aware split keeps each repeated-question group within one partition, but the rows inside that partition still provide different targets for the same normalized text.

This distinction is important when designing the next experiment: aggregate the labels at normalized-question-group level within each partition, then train a separate multi-label technique head. Keep the original row-level CE checkpoint and test metrics unchanged as the baseline.
