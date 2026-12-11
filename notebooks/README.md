# Notebooks

## Current contents

- `Phase5_Demo_Application_Clean.ipynb`: cleaned Phase 5 demo notebook. The user reports that it ran successfully in Colab on 2026-12-11, including checkpoint loading, prior reconstruction, output-shape checks, a sample alert inference, and Gradio UI prediction. The committed GitHub copy has no saved outputs; see `docs/phase5_notebook_audit.md`.
- The original `Phase5_Demo_Application.ipynb` remains at the repository root as historical material. Its 29 source cells were preserved; saved outputs and execution counts are absent from the current GitHub copy. Static review still found missing definitions/imports and hidden-runtime dependencies, so it is not the recommended reproducibility entry point.

## Missing phase notebooks

The repository currently does not contain the original Phase 2, Phase 3, or Phase 4 notebooks. They must be retrieved from the user's project workspace and reviewed before being added. Do not create substitute notebooks or claim these phases are archived here when they are not.

## Before adding notebooks

For each notebook:
- verify successful execution order and required input files;
- remove outputs containing secrets, personal information, Drive identifiers, private paths, or unrelated diagnostics from public copies;
- check stale or contradictory code cells;
- document exact dataset/checkpoint provenance;
- test reproducibility from a clean runtime;
- preserve the original scientific workflow and clearly document any cleanup.

Do not claim that research metrics have been reproduced merely because the demo application launches.
