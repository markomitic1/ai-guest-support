import joblib
import re

from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / "models/improved_model.joblib"

model = joblib.load(MODEL_PATH)

CONFIDENCE_THRESHOLD = 0.40

priorities = {
    "Safety": "Critical",
    "Access": "High",
    "Maintenance": "High",
    "Cleanliness": "Medium",
    "Payment": "Medium",
    "Reservation": "Medium",
    "Complaint": "Medium",
    "General Inquiry": "Low"
}

safety_keywords = [
    "gas",
    "fire",
    "flame",
    "flames",
    "smoke",
    "sparks",
    "burning",
    "carbon monoxide",
    "break in",
    "break into",
    "force the door",
    "forced entry",
    "electric shock",
    "unsafe",
    "explosion",
    "emergency",
    "danger"
]


def detect_safety_risk(message):

    text = message.lower()

    matches = []

    for keyword in safety_keywords:

        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, text):
            matches.append(keyword)

    return matches


def classify_message(message):

    probabilities = model.predict_proba([message])[0]

    best_index = probabilities.argmax()

    predicted_category = model.classes_[best_index]

    confidence = float(probabilities[best_index])

    category = predicted_category

    priority = priorities[category]

    human_review = False

    reasons = []

    safety_matches = detect_safety_risk(message)

    if safety_matches:

        category = "Safety"
        priority = "Critical"
        human_review = True

        reasons.append(
            "Safety keywords detected: "
            + ", ".join(safety_matches)
        )

    if predicted_category == "Safety":

        human_review = True

        reasons.append(
            "Potential safety issue identified by ML model"
        )

    if confidence < CONFIDENCE_THRESHOLD:

        human_review = True

        reasons.append(
            "Low model confidence"
        )

    return {
        "message": message,
        "model_prediction": predicted_category,
        "final_category": category,
        "priority": priority,
        "confidence": confidence,
        "human_review": human_review,
        "safety_override": bool(safety_matches),
        "reasons": reasons
    }


def display_result(result):

    print("\n" + "=" * 55)

    print("AI GUEST SUPPORT - CLASSIFICATION")

    print("=" * 55)

    print("Message:", result["message"])

    print("Model prediction:", result["model_prediction"])

    print("Final category:", result["final_category"])

    print("Priority:", result["priority"])

    print(f"Model confidence: {result['confidence']:.2%}")

    print(
        "Safety override:",
        "YES" if result["safety_override"] else "NO"
    )

    print(
        "Human review:",
        "REQUIRED" if result["human_review"] else "NOT FLAGGED"
    )

    if result["reasons"]:

        print("\nReview reasons:")

        for reason in result["reasons"]:
            print("-", reason)

    print("=" * 55)


if __name__ == "__main__":

    print("AI Guest Support Assistant")
    print("Local AI inference")
    print("Type 'exit' to close the program.")

    while True:

        message = input("\nEnter guest message: ").strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        result = classify_message(message)

        display_result(result)