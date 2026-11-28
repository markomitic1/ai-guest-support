import pandas as pd
import numpy as np
import joblib
import time

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report
)

df = pd.read_csv("data/guest_messages.csv")
test_df = pd.read_csv("data/test_messages.csv")

train_df = df[
    ~df["group_id"].isin(test_df["group_id"])
]

X_train = train_df["message"]
y_train = train_df["category"]

X_test = test_df["message"]
y_test = test_df["category"]

assert set(train_df["group_id"]).isdisjoint(
    test_df["group_id"]
)

model = Pipeline([
    ("features", FeatureUnion([
        ("word_tfidf", TfidfVectorizer(
            analyzer="word",
            ngram_range=(1, 2),
            sublinear_tf=True
        )),
        ("char_tfidf", TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            sublinear_tf=True
        ))
    ])),
    ("classifier", LogisticRegression(
        C=1.0,
        max_iter=1000,
        random_state=42
    ))
])

start = time.perf_counter()

model.fit(X_train, y_train)

training_time = time.perf_counter() - start

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

macro_f1 = f1_score(
    y_test,
    predictions,
    average="macro"
)

report = classification_report(
    y_test,
    predictions,
    output_dict=True,
    zero_division=0
)

safety_recall = report["Safety"]["recall"]
safety_precision = report["Safety"]["precision"]

model_path = Path("models/improved_model.joblib")

joblib.dump(model, model_path)

model_size = model_path.stat().st_size / (1024 ** 2)

model.predict_proba([X_test.iloc[0]])

latencies = []

for message in X_test:
    start = time.perf_counter()

    model.predict_proba([message])

    latencies.append(
        (time.perf_counter() - start) * 1000
    )

average_latency = np.mean(latencies)
p95_latency = np.percentile(latencies, 95)

print("\nIMPROVED MODEL V2")
print("=" * 60)

print(f"Accuracy: {accuracy:.4f}")
print(f"Macro F1: {macro_f1:.4f}")
print(f"Safety Recall: {safety_recall:.4f}")
print(f"Safety Precision: {safety_precision:.4f}")
print(f"Training time: {training_time:.4f} s")
print(f"Model size: {model_size:.4f} MB")
print(f"Average latency: {average_latency:.4f} ms")
print(f"P95 latency: {p95_latency:.4f} ms")

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

results = pd.DataFrame([{
    "model": "improved_model_v2",
    "accuracy": accuracy,
    "macro_f1": macro_f1,
    "safety_recall": safety_recall,
    "safety_precision": safety_precision,
    "training_time_seconds": training_time,
    "model_size_mb": model_size,
    "average_latency_ms": average_latency,
    "p95_latency_ms": p95_latency
}])

results.to_csv(
    "results/improved_model_v2.csv",
    index=False
)

print("\nImproved model saved successfully!")