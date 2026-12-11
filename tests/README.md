# Tests

The Phase 4 artifact checks validate row counts, alert ordering, saved technique predictions, tactic threshold metrics, and both documented Macro Average Precision scopes.

Run from the repository root:

```bash
python -m unittest discover -s tests -v
```

These tests validate consistency of the committed Phase 4 CSV artifacts. They do not reproduce model inference, training, or the full Phase 2/3 experiments.
