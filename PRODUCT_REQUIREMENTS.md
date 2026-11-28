# Product Requirements Document (PRD)

## 1. Product Overview

Product Name: AI Guest Support
Version: 1.0
Status: Experimental Prototype
Target Industry: Short-Term Rentals and Hospitality

## 2. Problem Statement

Property managers handle a wide range of guest messages,
from routine reservation inquiries to critical safety incidents.

Manual message classification creates operational overhead
and may delay the identification of urgent situations.

## 3. Target Users

- Property managers
- Short-term rental operators
- Guest support teams
- Hospitality operations managers

## 4. Product Goals

- Reduce manual message classification workload.
- Improve identification of urgent guest requests.
- Provide transparent AI-assisted recommendations.
- Maintain human oversight for uncertain and critical cases.
- Enable lightweight and privacy-conscious local inference.

## 5. User Stories

| ID | User Story |
|---|---|
| US-01 | As a property manager, I want guest messages to be automatically categorized so that I can organize incoming requests. |
| US-02 | As a support agent, I want urgent messages to receive higher priority so that I can respond appropriately. |
| US-03 | As a property manager, I want uncertain predictions to be flagged for human review. |
| US-04 | As a support agent, I want to understand why a message was escalated. |
| US-05 | As a property manager, I want guest messages to be processed locally without external AI APIs. |

## 6. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Classify messages into eight operational categories. | Must Have |
| FR-02 | Assign operational priority to each message. | Must Have |
| FR-03 | Display model confidence scores. | Must Have |
| FR-04 | Detect potential safety incidents using explicit rules. | Must Have |
| FR-05 | Flag uncertain predictions for human review. | Must Have |
| FR-06 | Explain escalation reasons. | Must Have |
| FR-07 | Support interactive message input. | Must Have |
| FR-08 | Support multilingual messages. | Future |
| FR-09 | Integrate with property management platforms. | Future |

## 7. Non-Functional Requirements

| ID | Requirement | Target |
|---|---|---|
| NFR-01 | Classification Accuracy | >= 85% |
| NFR-02 | Macro F1-score | >= 0.80 |
| NFR-03 | Safety Recall | >= 95% |
| NFR-04 | P95 Inference Latency | <= 200 ms |
| NFR-05 | Model Size | <= 150 MB |
| NFR-06 | Data Processing | Local inference |
| NFR-07 | Transparency | Explain escalation reasons |

## 8. Message Categories

- Access
- Cleanliness
- Complaint
- General Inquiry
- Maintenance
- Payment
- Reservation
- Safety

## 9. Success Metrics

- Classification accuracy
- Macro F1-score
- Safety recall and precision
- Human review rate
- Error detection rate
- Unreviewed message accuracy
- Inference latency
- Model size

## 10. MVP Scope

The MVP includes local message classification, priority
assignment, safety guardrails, confidence-based escalation,
and an interactive command-line interface.

## 11. Out of Scope

- Autonomous responses to guests
- Automated emergency response
- Live booking platform integrations
- Production deployment
- Real-time operational monitoring

## 12. Release Criteria

Production deployment requires satisfactory performance
against the defined targets, representative real-world
validation, comprehensive safety testing, and an
operational human review workflow.

The current prototype is intended for experimental
evaluation only.