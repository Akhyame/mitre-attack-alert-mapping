# Phase 5 notebook — audit and execution record

Date: 2026-12-11  
Repository: `Akhyame/mitre-attack-alert-mapping`, branch `main`.

## Scope

Two notebooks were inspected:
- Original: `Phase5_Demo_Application.ipynb` (repository root).
- Cleaned demo: `notebooks/Phase5_Demo_Application_Clean.ipynb`.

The original notebook received a static inspection. The cleaned notebook was executed by the user in Google Colab; the reviewer did not directly control that Colab runtime. Therefore, execution results below are recorded as user-reported evidence, not as an independently replayed run.

## Original notebook — static findings

1. The notebook contains 29 cells: 29 code cells and 0 Markdown cells.
2. It begins with Google Drive mounting, Drive API authentication, directory inspection, and file-movement/diagnostic operations. These are mixed into the application notebook rather than separated from model inference.
3. The visible source references `phase5_folder_id` in cell 4, but that identifier does not appear in any other cell's source. The saved output therefore cannot establish that the current visible notebook source runs in order from a clean runtime.
4. The model-reconstruction cell (cell 21) uses `nn.Module`, `BertConfig`, and `BertModel`, but the notebook source contains no import for `torch.nn as nn`, `BertConfig`, or `BertModel`.
5. The model-reconstruction cell uses `NUM_TECHNIQUES` and `NUM_TACTICS`; these names are not visibly initialized elsewhere in the original notebook source.
6. Cell 22 references `test_inputs`, which is not created in any other visible cell.
7. A visible `device = ...` assignment does not appear in the original notebook source, although later cells use `device`.
8. The original notebook uses personal Google Drive paths. Its GitHub copy was sanitized on 2026-12-11: all 37 saved outputs (including Drive identifiers) were removed and execution counts reset. The 29 cells and source code were preserved. The user's local copy was not modified.
9. A static scan found no obvious common API-token, password, or private-key patterns. This is not a guarantee that every possible secret format is absent.
10. Before sanitization, the original notebook had 37 saved outputs, including Drive folder/file IDs, personal Drive paths, file inventory information, and checkpoint sizes. Those outputs have been removed from the GitHub copy; all 29 cells remain.

## Cleaned notebook — structure and static checks

File: `notebooks/Phase5_Demo_Application_Clean.ipynb`.

- Valid Jupyter Notebook JSON (nbformat 4).
- 17 cells: 9 Markdown and 8 code.
- Explicit imports, device selection, paths, checkpoint loading, model dimensions, train-only prior reconstruction, tokenizer, model class, inference function, and Gradio setup.
- No saved execution outputs in the GitHub copy.
- The clean notebook uses `weights_only=False` to load the project's own checkpoints because they contain Python metadata. Only load trusted checkpoints produced by this project.
- It retains a Google Drive path assumption for the user's project folder.

## User-reported Colab execution — 2026-12-11

The user executed the cleaned notebook in Colab and reported the following outputs:

1. Environment: Google Drive mounted; PyTorch 2.14.1+cu130; CUDA available; Gradio 6.33.0; device `cuda`.
2. Checkpoints: technique and tactic checkpoints loaded; both reported `bert-base-uncased`, max length 256, 529 technique labels, 14 tactic labels; mappings coherent.
3. Dataset and priors: 9,008 train examples; 529 technique classes; zero classes without train positives; prior range 0.0002097095522701059 to 0.03240012582573136.
4. Model outputs: technique tensor shape `(1, 529)`; tactic tensor shape `(1, 14)`.
5. Inference smoke test for `WINWORD.exe spawned powershell.exe with -NoProfile -EncodedCommand.` returned Top-5 techniques T1059.001, T1059.003, T1059.005, T1027.010, and T1106, and tactic TA0005. The user reported that the UI output matched the direct function output.
6. Gradio: interface displayed and accepted an alert; prediction tables were returned. A Gradio 6 theme deprecation warning appeared, but no launch-blocking error was reported.
7. Hugging Face emitted an unauthenticated-request warning; tokenizer files downloaded successfully. A Hugging Face token is not required for this tested public model access.
8. Saving a copy to Drive failed because the user's Drive storage quota was exceeded. The user downloaded a local `.ipynb` copy, but it was not uploaded to GitHub during this audit.

These checks demonstrate a successful user-reported Colab smoke test for the cleaned demo. They do not independently reproduce the research metrics, validate predictions against ground truth, or establish performance on real SIEM telemetry.

## Remaining limitations and risks

- The GitHub copy has no saved execution outputs; the Colab test is documented here from the user's reported console results.
- The test used a single illustrative alert. It is a smoke test, not a systematic evaluation.
- The interface displays raw model scores that are not calibrated confidence estimates.
- The Gradio 6 warning about moving `theme` from `Blocks` to `launch()` is non-blocking but should be cleaned up.
- [x] The original notebook's 37 saved outputs were removed from the GitHub copy; execution counts were reset (2026-12-11).
- The research metrics in `docs/results_summary.md` remain pending independent reproduction from saved predictions and original experiment artifacts.

## Status

- [x] Original notebook statically inspected.
- [x] Clean notebook created and structurally validated.
- [x] User-reported Colab execution and UI smoke test completed.
- [x] GitHub copy of the original notebook sanitized without changing source cells or the user's local copy.
- [ ] Clean notebook execution outputs or a reproducible execution log archived without personal identifiers.
- [ ] Research metrics independently reproduced from saved predictions.
- [ ] Dependency versions pinned and documented.
- [ ] Automated tests added.

No scientific labels, model weights, research metrics, or original notebook source were changed during this audit update.
