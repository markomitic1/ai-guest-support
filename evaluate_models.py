import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import time

from pathlib import Path
from sklearn.metrics import confusion_matrix


Path("results").mkdir(exist_ok=True)

df = pd.read_csv("data/test_messages.csv")

X_test = df["message"]
y_test = df["category"]

categories = sorted(y_test.unique())

comparison = pd.read_csv(
    "results/model_comparison.csv"
)

model_names = [
    "naive_bayes",
    "logistic_regression"
]

latency_results = []

for name in model_names:

    model = joblib.load(
        f"models/{name}.joblib"
    )

    predictions = model.predict(X_test)

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=categories
    )

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=categories,
        yticklabels=categories
    )

    plt.title(f"Confusion Matrix - {name}")
    plt.xlabel("Predicted Category")
    plt.ylabel("Actual Category")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig(
        f"results/{name}_confusion_matrix.png",
        dpi=150
    )

    plt.close()

    model.predict_proba([X_test.iloc[0]])

    latencies = []

    for message in X_test:

        start = time.perf_counter()

        model.predict_proba([message])

        elapsed = time.perf_counter() - start

        latencies.append(elapsed * 1000)

    average_latency = np.mean(latencies)
    p95_latency = np.percentile(latencies, 95)

    latency_results.append({
        "model": name,
        "average_latency_ms": average_latency,
        "p95_latency_ms": p95_latency
    })

    print(f"\nModel: {name}")
    print(f"Average latency: {average_latency:.4f} ms")
    print(f"P95 latency: {p95_latency:.4f} ms")


latency_df = pd.DataFrame(latency_results)

comparison = comparison.drop(
    columns=["average_latency_ms", "p95_latency_ms"],
    errors="ignore"
)

comparison = comparison.merge(
    latency_df,
    on="model"
)

comparison.to_csv(
    "results/model_comparison.csv",
    index=False
)

metrics = [
    "accuracy",
    "macro_f1",
    "safety_recall"
]

plot_data = comparison.set_index("model")[metrics]

ax = plot_data.T.plot(
    kind="bar",
    figsize=(10, 6),
    color=["steelblue", "orange"]
)

plt.title("AI Model Performance Comparison")
plt.ylabel("Score")
plt.ylim(0, 1.15)
plt.xticks(rotation=0)
plt.legend(title="Model")

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f")

plt.tight_layout()

plt.savefig(
    "results/model_performance.png",
    dpi=150
)

plt.close()

print("\nFINAL EVALUATION:")
print(comparison.to_string(index=False))

print("\nEvaluation completed successfully!")