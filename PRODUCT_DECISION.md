# Product Decision & Trade-off Analysis

## 1. Executive Summary

Three machine learning models were developed and evaluated
for AI-assisted guest message classification.

The evaluation considered classification quality,
computational efficiency, safety risks, and operational
human review workload.

## 2. Model Selection

Results on the synthetic challenge dataset:

| Model | Accuracy | Macro F1 | Safety Recall |
|---|---:|---:|---:|
| Naive Bayes | 64.58% | 0.6433 | 50% |
| Logistic Regression | 66.67% | 0.6597 | 50% |
| Improved Model V2 | 75.00% | 0.7403 | 50% |

Decision: Select Improved Model V2 for the prototype.

Rationale:

- Highest observed classification accuracy.
- Highest observed Macro F1-score.
- Better generalization on the challenge dataset.
- Acceptable computational and memory requirements.

## 3. Computational Trade-offs

| Metric | Logistic Regression | Improved V2 |
|---|---:|---:|
| Average Latency | 0.446 ms | 1.031 ms |
| P95 Latency | 0.481 ms | 1.102 ms |
| Model Size | 0.0550 MB | 0.2296 MB |

Improved V2 increases computational complexity but remains
well within the defined latency and model size targets.

Latency measurements were obtained locally on the
development machine.

## 4. Safety Risk Identification

Despite achieving 75% classification accuracy,
Improved V2 identified only three of six safety messages
in the challenge dataset.

This exposed a significant limitation of relying
exclusively on machine learning predictions.

Decision: Introduce rule-based safety guardrails
and human review recommendations.

## 5. Hybrid System Performance

| Metric | ML Model | Hybrid System |
|---|---:|---:|
| Accuracy | 75.00% | 81.25% |
| Safety Recall | 50% | 100% |
| Safety Precision | 60% | 75% |
| Missed Safety Cases | 3 | 0 |

The safety guardrails improved observed safety detection
without retraining the underlying machine learning model.

## 6. Confidence Threshold Optimization

| Threshold | Human Review Rate | Error Detection | Unreviewed Accuracy |
|---|---:|---:|---:|
| 30% | 41.67% | 77.78% | 92.86% |
| 40% | 56.25% | 100% | 100% |
| 50% | 62.50% | 100% | 100% |
| 60% | 81.25% | 100% | 100% |
| 70% | 87.50% | 100% | 100% |
| 80% | 95.83% | 100% | 100% |

Decision: Select a 40% experimental confidence threshold.

Compared with the initial 60% threshold:

- Human review flags decreased from 39 to 27.
- Flagged review workload decreased by 30.77%.
- Unflagged messages increased from 9 to 21.
- All nine remaining classification errors were flagged.

The threshold was selected using the challenge dataset
and requires further independent validation.

## 7. Release Readiness

| Requirement | Target | Observed Result | Status |
|---|---:|---:|---|
| System Accuracy | >= 85% | 81.25% | FAIL |
| Model Macro F1 | >= 0.80 | 0.7403 | FAIL |
| System Safety Recall | >= 95% | 100% | Experimental Pass |
| Model P95 Latency | <= 200 ms | 1.102 ms | PASS |
| Model Size | <= 150 MB | 0.2296 MB | PASS |
| Local Inference | Required | Implemented | PASS |
| Real-world Validation | Required | Not performed | FAIL |

## 8. Final Product Decision

Prototype Evaluation: GO

Production Deployment: NO-GO

The prototype demonstrates the potential value of
AI-assisted message triage, but the available evidence
does not support production deployment.

## 9. Next Steps

1. Collect representative, privacy-preserving data.
2. Expand safety and robustness evaluation.
3. Calibrate model confidence estimates.
4. Validate the selected threshold on unseen data.
5. Implement an operational human review workflow.
6. Conduct a controlled pilot before production release.