import pandas as pd
import matplotlib.pyplot as plt
import predict

from sklearn.metrics import (
    accuracy_score,
    recall_score,
    precision_score
)

df = pd.read_csv("data/challenge_messages.csv")

thresholds = [0.30, 0.40, 0.50, 0.60, 0.70, 0.80]

summary = []

for threshold in thresholds:

    predict.CONFIDENCE_THRESHOLD = threshold

    rows = []

    for _, row in df.iterrows():

        result = predict.classify_message(row["message"])

        rows.append({
            "message": row["message"],
            "actual_category": row["category"],
            "model_prediction": result["model_prediction"],
            "final_category": result["final_category"],
            "confidence": result["confidence"],
            "human_review": result["human_review"],
            "safety_override": result["safety_override"],
            "priority": result["priority"]
        })

    evaluation = pd.DataFrame(rows)

    actual = evaluation["actual_category"]
    predicted = evaluation["final_category"]

    errors = evaluation[actual != predicted]

    reviewed = evaluation[evaluation["human_review"]]

    unreviewed = evaluation[~evaluation["human_review"]]

    safety_recall = recall_score(
        actual == "Safety",
        predicted == "Safety",
        zero_division=0
    )

    safety_precision = precision_score(
        actual == "Safety",
        predicted == "Safety",
        zero_division=0
    )

    error_detection_rate = (
        errors["human_review"].mean()
        if len(errors) > 0 else 1.0
    )

    unreviewed_accuracy = (
        accuracy_score(
            unreviewed["actual_category"],
            unreviewed["final_category"]
        )
        if len(unreviewed) > 0 else float("nan")
    )

    summary.append({
        "confidence_threshold": threshold,
        "system_accuracy": accuracy_score(actual, predicted),
        "safety_recall": safety_recall,
        "safety_precision": safety_precision,
        "human_review_rate": len(reviewed) / len(evaluation),
        "error_detection_rate": error_detection_rate,
        "unreviewed_accuracy": unreviewed_accuracy,
        "unreviewed_messages": len(unreviewed),
        "safety_overrides": evaluation["safety_override"].sum()
    })

    if threshold == 0.60:

        evaluation.to_csv(
            "results/safety_predictions.csv",
            index=False
        )

results = pd.DataFrame(summary)

results.to_csv(
    "results/safety_evaluation.csv",
    index=False
)

print("\nRESPONSIBLE AI EVALUATION")
print("=" * 70)
print(results.round(4).to_string(index=False))

plt.figure(figsize=(10, 6))

plt.plot(
    results["confidence_threshold"],
    results["human_review_rate"],
    marker="o",
    label="Human Review Rate"
)

plt.plot(
    results["confidence_threshold"],
    results["error_detection_rate"],
    marker="s",
    label="Error Detection Rate"
)

plt.plot(
    results["confidence_threshold"],
    results["unreviewed_accuracy"],
    marker="^",
    label="Unreviewed Accuracy"
)

plt.xlabel("Confidence Threshold")
plt.ylabel("Score")
plt.title("Responsible AI - Confidence Threshold Trade-offs")
plt.ylim(0, 1.05)
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig(
    "results/confidence_tradeoff.png",
    dpi=150
)

plt.close()

print("\nResponsible AI evaluation completed!")