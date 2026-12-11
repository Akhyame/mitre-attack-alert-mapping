# Phase 5 — Functional Test Record

**Project:** Automatic Mapping of Security Alerts to MITRE ATT&CK  
**Component:** Phase 5 Gradio demonstration application  
**Verification date:** 2026-12-11  
**Status:** Functional smoke tests passed; prediction quality is not certified by these tests.

## 1. Test objective

Verify that the Phase 5 application can accept a security-alert description, execute model inference, and render the ranked technique candidates and thresholded tactic outputs without a runtime error.

These are functional smoke tests. They do not establish that every prediction is correct or that the application is ready for autonomous operational SIEM use.

## 2. Test environment and application behavior

- The Phase 5 notebook was executed in Google Colab using the project's existing checkpoints and label mappings.
- The Gradio interface opened successfully.
- The Analyze action returned a Top-5 technique ranking and a tactic result/message.
- The tactic threshold displayed by the interface is **0.32**.
- The fallback message was corrected to interpolate the configured threshold dynamically. The verified output was: `Aucune tactique ne dépasse le seuil de 0.32.`

## 3. Functional test cases

### Test 1 — Suspicious remote login and PowerShell activity

**Input summary:** Multiple failed logins on a Windows server, an unusual IP address, a subsequent successful login, and suspicious PowerShell execution.

**Observed Top-5 techniques:**

| Rank | Technique ID | Score |
|---:|---|---:|
| 1 | T1133 | 0.007413 |
| 2 | T1547 | 0.005287 |
| 3 | T1036.004 | 0.004917 |
| 4 | T1555.001 | 0.004902 |
| 5 | T1574.001 | 0.004696 |

**Observed tactics:**

| Tactic ID | Score |
|---|---:|
| TA0003 | 0.556365 |
| TA0004 | 0.660731 |
| TA0005 | 0.432091 |

**Result:** The application returned both technique and tactic outputs without an error. Semantic correctness of each prediction was not established by this functional test.

### Test 2 — Brute-force attempts followed by PowerShell execution

**Input summary:** Repeated failed authentication attempts against an administrator account from an external IP, a later successful login, and PowerShell downloading and executing a script.

**Observed Top-5 techniques:**

| Rank | Technique ID | Score |
|---:|---|---:|
| 1 | T1547.008 | 0.005124 |
| 2 | T1659 | 0.004967 |
| 3 | T1547.013 | 0.004685 |
| 4 | T1110.002 | 0.004597 |
| 5 | T1546.016 | 0.004170 |

**Observed tactics message:** `Aucune tactique ne dépasse le seuil de 0.32.`

**Result:** The application returned the ranked techniques and the corrected threshold message without an error. The ranking includes a potentially related brute-force technique (T1110.002), but the overall prediction set requires further quality evaluation.

## 4. Interpretation and limitations

- **Functional status:** Passed for the two manually submitted examples.
- **Prediction quality:** Not validated by these smoke tests. A successful inference call only confirms that the pipeline executed and rendered outputs.
- Technique scores are ranking scores from the model and must not be presented as calibrated probabilities.
- The Top-5 list represents five candidate techniques, not five confirmed techniques observed in the alert.
- Tactic predictions are selected using the configured threshold of 0.32; threshold crossing does not prove that a tactic is present.
- The two examples are illustrative manual tests, not a statistically representative evaluation dataset.
- The application remains a research/academic demonstrator, not an autonomous production SIEM classifier.

## 5. Follow-up work

1. Build a reviewed evaluation set with clear ground-truth technique and tactic labels.
2. Inspect false positives and false negatives, including ambiguous alert descriptions.
3. Compare model variants using the same held-out test set and report Top-1, Top-5, macro-F1, and tactic micro/macro-F1 as appropriate.
4. Investigate class imbalance, label quality, and the single-label technique-ranking formulation before changing the training pipeline.
5. Preserve the current model and metrics as the baseline; do not replace it unless a candidate model demonstrates a reliable improvement.

---
