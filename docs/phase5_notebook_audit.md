# Phase 5 notebook — preliminary reproducibility audit

Date: 2026-12-11  
File reviewed: `Phase5_Demo_Application.ipynb` (repository root, branch `main`)

## Scope

This is a static inspection of the notebook JSON and visible cell source. The notebook was not executed in a fresh Colab runtime, so this note does not claim that the application has been re-run or that its outputs have been independently reproduced.

## Verified observations

1. The notebook contains 29 cells: 29 code cells and **0 Markdown cells**. It has no explanatory section structure for a reader opening it from GitHub.
2. The notebook begins with Google Drive mounting, Drive API authentication, directory inspection, and file-movement/diagnostic operations. These are mixed into the application notebook rather than separated from model inference.
3. The visible source references `phase5_folder_id` in cell 4, but that identifier does not appear in any other cell's source. The saved output therefore cannot establish that the current visible notebook source runs in order from a clean runtime.
4. The model-reconstruction cell (cell 21) uses `nn.Module`, `nn.Dropout`, `BertConfig`, and `BertModel`, but the notebook source contains no import for `torch.nn as nn`, `BertConfig`, or `BertModel`. Those names may have existed in an earlier interactive runtime, but they are not defined in the notebook's visible cells.
5. The model-reconstruction cell uses `NUM_TECHNIQUES` and `NUM_TACTICS`; these names appear only in that cell and are not visibly initialized elsewhere in the notebook.
6. Cell 22 references `test_inputs`, which is not created in any other visible cell. This suggests a validation cell dependent on hidden runtime state.
7. A visible `device = ...` assignment does not appear in the notebook source, although later cells use `device`.
8. The notebook uses personal Google Drive paths. These are not API secrets, but they make the notebook dependent on the original Drive folder layout.
9. No obvious API token or password pattern was found in the code during the earlier scan. This is not a guarantee that every possible secret format is absent.

## What this means

The notebook contains useful implementation and demo evidence, but **its current GitHub copy is not yet demonstrated to be reproducible from a fresh runtime**. The saved outputs may come from a richer Colab session than the source currently records. This is a documentation and reproducibility issue; it does not, by itself, invalidate the trained models or the reported experimental results.

## Recommended correction plan

- Preserve this original notebook unchanged as historical evidence.
- Create a separate cleaned notebook under `notebooks/`.
- Put all imports, constants, device selection, model definitions, and test-input creation explicitly in executable cells before use.
- Separate optional Drive setup from the inference/application logic.
- Add Markdown headings and short explanations.
- Keep checkpoints and datasets out of Git; document the expected paths and required files.
- Run the cleaned notebook from a fresh Colab runtime before claiming reproducibility.

## Status

- [x] Original notebook inspected from GitHub.
- [x] Static cell-structure and missing-definition checks performed.
- [ ] Clean notebook created.
- [ ] Clean notebook executed from a fresh runtime.
- [ ] Outputs and model predictions compared against the existing recorded demo.

No scientific labels, model weights, metrics, or original notebook content were changed during this inspection.
