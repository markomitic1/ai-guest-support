
# AI Guest Support – Intelligent Message Triage

## Project Overview

AI Guest Support is a machine learning prototype designed
to classify guest messages, assign operational priorities,
identify potential safety risks, and recommend human review
in the short-term rental industry.

The project combines machine learning, product management,
Responsible AI principles, and data-driven decision-making.

## Business Problem

Property managers receive messages covering reservations,
payments, maintenance, access issues, complaints, and
potential emergencies.

Manual message triage can increase operational workload
and delay responses to critical situations.

This prototype explores how AI-assisted classification
could improve operational efficiency while maintaining
human oversight.

## Product Objectives

- Automate initial guest message classification.
- Identify potentially critical safety incidents.
- Reduce unnecessary manual message reviews.
- Enable lightweight, local AI inference.
- Maintain transparency and human oversight.

## Technical Approach

Three machine learning models were developed and evaluated:

- Multinomial Naive Bayes
- Logistic Regression
- Improved Logistic Regression with combined word-level
  and character-level TF-IDF features

The project uses a synthetic dataset of 1,600 messages
across eight operational categories.

Group-based data separation was used to reduce leakage
between variations of the same base messages.

An additional challenge dataset of 48 synthetic messages
was created to evaluate model generalization.

## Model Benchmarking

Results on the challenge dataset:

| Model | Accuracy | Macro F1 | Safety Recall |
|---|---:|---:|---:|
| Naive Bayes | 64.58% | 0.6433 | 50% |
| Logistic Regression | 66.67% | 0.6597 | 50% |
| Improved Model V2 | 75.00% | 0.7403 | 50% |

Improved Model V2 achieved the strongest classification
performance among the evaluated models.

## Responsible AI

The prototype implements:

- Rule-based safety guardrails
- Confidence-based escalation
- Human review recommendations
- Transparent escalation reasons
- Local inference without external AI APIs

Potential safety incidents receive critical priority
and are flagged for human review.

## System Performance

After introducing rule-based safety guardrails:

| Metric | ML Model | Hybrid System |
|---|---:|---:|
| Accuracy | 75.00% | 81.25% |
| Safety Recall | 50% | 100% |
| Safety Precision | 60% | 75% |

These results were obtained on a small synthetic
challenge dataset and do not establish production safety.

## Confidence Threshold Optimization

Six confidence thresholds were evaluated to identify
the trade-off between operational workload and
classification risk.

Reducing the experimental threshold from 60% to 40%:

- Reduced flagged human reviews from 39 to 27 messages.
- Reduced review workload by 30.77%.
- Maintained detection of all nine remaining
  classification errors on the challenge dataset.
- Increased unflagged messages from 9 to 21.

The selected threshold requires further independent
validation before production use.

![Confidence Threshold Analysis](results/confidence_tradeoff.png)

## Product Decision

Prototype evaluation: GO

Production deployment: NO-GO

Further validation is required using representative,
real-world data, calibrated confidence estimates,
and more comprehensive safety testing.

## Technology Stack

- Python
- pandas
- NumPy
- scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Git

## Getting Started

Install the dependencies:

    python -m pip install -r requirements.txt

Run the interactive prototype:

    python predict.py

To reproduce the experiments:

    python generate_dataset.py
    python train_models.py
    python evaluate_models.py
    python improve_model.py
    python challenge_test.py
    python evaluate_safety.py

## Limitations

- Synthetic training and evaluation data.
- Limited linguistic diversity.
- Small safety evaluation sample.
- Uncalibrated model confidence estimates.
- Keyword-based safety rules may miss contextual risks.
- Human review is recommended but not integrated
  with a live operational workflow.
- No production deployment or real-world validation.

## Future Roadmap

- Privacy-preserving collection of real-world messages.
- Multilingual classification.
- Confidence calibration.
- Expanded safety and robustness testing.
- Human feedback integration.
- Operational monitoring and performance dashboards.

## Project Focus

AI Product Management | Machine Learning |
Responsible AI | Model Benchmarking |
Product Analytics | Data-Driven Decision-Making
