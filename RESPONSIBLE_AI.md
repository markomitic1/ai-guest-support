# Responsible AI & Risk Management

## 1. Overview

AI Guest Support is designed as a decision-support
prototype rather than an autonomous decision-maker.

Responsible AI considerations informed the design,
evaluation, and release decisions.

## 2. Responsible AI Principles

| Principle | Implementation or Consideration |
|---|---|
| Reliability and Safety | Rule-based safety guardrails and safety evaluation |
| Privacy and Security | Synthetic data and local inference |
| Transparency | Confidence scores and escalation explanations |
| Accountability | Human review recommendations |
| Fairness | Identified as an area requiring further evaluation |
| Inclusiveness | Multilingual support identified as future work |

## 3. Safety Guardrails

The system uses a rule-based safety detection layer
independently of the machine learning classifier.

When a safety keyword is detected:

- The final category becomes Safety.
- The message receives Critical priority.
- Human review is required.
- The reason for escalation is displayed.

The rules cover potential fire, gas, electrical,
security, and other emergency-related incidents.

## 4. Confidence-Based Escalation

Predictions below the experimental confidence threshold
of 40% are flagged for human review.

Model confidence scores are not calibrated probabilities
of correctness.

High-confidence predictions can still be incorrect.

## 5. Human Oversight

Human review is recommended when:

- A safety keyword is detected.
- The ML model predicts a Safety category.
- Model confidence is below the selected threshold.

The prototype does not automatically respond to guests,
resolve incidents, or contact emergency services.

Human review is represented by an escalation flag.
A live human review workflow has not been implemented.

## 6. Risk Register

| Risk | Impact | Mitigation |
|---|---|---|
| Missed safety incident | Critical | Safety rules and human review flags |
| False safety alarm | Medium | Human verification |
| Incorrect classification | Medium | Confidence-based escalation |
| Overconfident prediction | High | Future confidence calibration |
| Synthetic data bias | High | Representative real-world validation |
| Language-related bias | High | Future multilingual evaluation |
| Excessive manual workload | Medium | Threshold trade-off analysis |
| Privacy exposure | High | Synthetic data and local inference |
| Overreliance on AI | High | Decision-support-only product scope |

## 7. Evaluation Findings

On a synthetic challenge dataset of 48 messages:

- Safety recall increased from 50% to 100%.
- System accuracy increased from 75% to 81.25%.
- Review flags decreased by 30.77% after threshold selection.
- All remaining classification errors were flagged at 40%.

Only six safety examples were included.

These results do not establish production reliability
or guarantee the detection of real-world emergencies.

## 8. Known Limitations

- Limited synthetic training and evaluation data.
- Keyword rules do not fully understand context.
- Negation and ambiguous language may cause false alarms.
- Safety incidents without known keywords may be missed.
- Confidence scores are not calibrated.
- Fairness across languages and user groups is untested.
- No live operational human review workflow.
- No production monitoring.

## 9. Responsible Release Decision

The prototype is suitable for demonstration and
experimental evaluation.

Production deployment is not recommended without
additional validation, safety testing, and operational
human oversight.