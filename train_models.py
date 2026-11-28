import pandas as pd
import joblib
import time

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, f1_score, classification_report


df = pd.read_csv("data/guest_messages.csv")

groups = df[["group_id", "category"]].drop_duplicates()

train_groups, test_groups = train_test_split(
    groups,
    test_size=0.2,
    random_state=42,
    stratify=groups["category"]
)

train_df = df[df["group_id"].isin(train_groups["group_id"])]
test_df = df[df["group_id"].isin(test_groups["group_id"])]

X_train = train_df["message"]
y_train = train_df["category"]

X_test = test_df["message"]
y_test = test_df["category"]

print("Training messages:", len(train_df))
print("Testing messages:", len(test_df))

assert set(train_df["group_id"]).isdisjoint(test_df["group_id"])

models = {
    "naive_bayes": MultinomialNB(),
    "logistic_regression": LogisticRegression(
        max_iter=1000,
        random_state=42
    )
}

Path("models").mkdir(exist_ok=True)
Path("results").mkdir(exist_ok=True)

results = []

for name, classifier in models.items():

    print("\n" + "=" * 60)
    print("MODEL:", name)
    print("=" * 60)

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("classifier", classifier)
    ])

    start_time = time.perf_counter()

    pipeline.fit(X_train, y_train)

    training_time = time.perf_counter() - start_time

    predictions = pipeline.predict(X_test)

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

    print(f"Accuracy: {accuracy:.4f}")
    print(f"Macro F1-score: {macro_f1:.4f}")
    print(f"Safety Recall: {safety_recall:.4f}")
    print(f"Training time: {training_time:.4f} seconds")

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    model_path = Path(f"models/{name}.joblib")

    joblib.dump(pipeline, model_path)

    model_size = model_path.stat().st_size / (1024 ** 2)

    results.append({
        "model": name,
        "accuracy": accuracy,
        "macro_f1": macro_f1,
        "safety_recall": safety_recall,
        "training_time_seconds": training_time,
        "model_size_mb": model_size
    })

    print(f"Model size: {model_size:.4f} MB")
    print("Model saved:", model_path)

results_df = pd.DataFrame(results)

results_df.to_csv(
    "results/model_comparison.csv",
    index=False
)

test_df.to_csv(
    "data/test_messages.csv",
    index=False
)

print("\nFINAL MODEL COMPARISON:")
print(results_df.to_string(index=False))
