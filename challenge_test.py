import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report
)

messages = {
    "Safety": [
        "There is a strange gas odor near the stove",
        "Help, flames are coming from the oven",
        "Something electrical is making sparks",
        "A stranger is attempting to force the door open",
        "smoke everywhere pls help",
        "The carbon monoxide detector is beeping"
    ],
    "Access": [
        "We arrived but cannot get inside",
        "The keypad rejects our entry code",
        "Our keys are missing",
        "Door wont open pls help",
        "The entrance card stopped working",
        "We are stuck outside the property"
    ],
    "Maintenance": [
        "The freezer has stopped working",
        "Water is dripping from the ceiling",
        "The room is freezing because the radiator is broken",
        "wifi keeps disconnecting",
        "The kitchen tap is leaking",
        "We cannot get any warm water"
    ],
    "Cleanliness": [
        "There is hair all over the bathroom floor",
        "The bedding looks used",
        "We found leftover food under the sofa",
        "room is really dirty",
        "The kitchen surfaces are greasy",
        "Could someone clean the bathroom again"
    ],
    "Payment": [
        "You took money from my account two times",
        "Could you send me a receipt",
        "My bank rejected the transaction",
        "still waiting for my refund",
        "The final bill seems too high",
        "When will my deposit be released"
    ],
    "Reservation": [
        "We would like to stay two more nights",
        "Could we move our arrival to Friday",
        "We need to cancel our trip",
        "Can my friend join the booking",
        "Any availability for next month",
        "We accidentally selected the wrong dates"
    ],
    "Complaint": [
        "This experience has been very disappointing",
        "The listing looks nothing like the actual property",
        "People upstairs are making too much noise",
        "Your staff treated us badly",
        "This is not what we expected",
        "I am dissatisfied with the overall experience"
    ],
    "General Inquiry": [
        "When can we arrive at the property",
        "Do you have a place to park our car",
        "Could you share the internet password",
        "Are dogs permitted",
        "Is there a grocery store close by",
        "Does the property have a lift"
    ]
}

rows = []

for category, examples in messages.items():
    for message in examples:
        rows.append({
            "message": message,
            "category": category
        })

df = pd.DataFrame(rows)

df.to_csv(
    "data/challenge_messages.csv",
    index=False
)

models = {
    "naive_bayes": "models/naive_bayes.joblib",
    "logistic_regression": "models/logistic_regression.joblib",
    "improved_model_v2": "models/improved_model.joblib"
}

results = []

for name, path in models.items():

    model = joblib.load(path)

    predictions = model.predict(df["message"])

    probabilities = model.predict_proba(df["message"])

    confidence = probabilities.max(axis=1)

    report = classification_report(
        df["category"],
        predictions,
        output_dict=True,
        zero_division=0
    )

    accuracy = accuracy_score(
        df["category"],
        predictions
    )

    macro_f1 = f1_score(
        df["category"],
        predictions,
        average="macro"
    )

    results.append({
        "model": name,
        "accuracy": accuracy,
        "macro_f1": macro_f1,
        "safety_recall": report["Safety"]["recall"],
        "safety_precision": report["Safety"]["precision"],
        "average_confidence": confidence.mean()
    })

    df[f"{name}_prediction"] = predictions
    df[f"{name}_confidence"] = confidence

    print("\nMODEL:", name)
    print("=" * 60)

    print(classification_report(
        df["category"],
        predictions,
        zero_division=0
    ))

results_df = pd.DataFrame(results)

results_df.to_csv(
    "results/challenge_comparison.csv",
    index=False
)

df.to_csv(
    "results/challenge_predictions.csv",
    index=False
)

print("\nINDEPENDENT TEST RESULTS:")
print(results_df.to_string(index=False))

print("\nChallenge test completed!")