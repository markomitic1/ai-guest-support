import pandas as pd
import random
from pathlib import Path

random.seed(42)

categories = {
    "Safety": {
        "priority": "Critical",
        "messages": [
            "I smell gas in the apartment",
            "There is smoke coming from the kitchen",
            "The fire alarm is going off",
            "There are sparks coming from the socket",
            "Someone is trying to break into the apartment",
            "There is a strong burning smell",
            "I think there is a gas leak",
            "The electrical outlet is burning",
            "There is a fire in the building",
            "I feel unsafe inside the apartment"
        ]
    },
    "Access": {
        "priority": "High",
        "messages": [
            "I cannot unlock the front door",
            "The access code is not working",
            "I lost the apartment keys",
            "The key card does not work",
            "I am locked outside",
            "The smart lock is not responding",
            "I cannot enter the building",
            "The entrance door is locked",
            "My key is stuck in the lock",
            "The provided PIN is incorrect"
        ]
    },
    "Maintenance": {
        "priority": "High",
        "messages": [
            "The heating is not working",
            "There is no hot water",
            "The air conditioner is broken",
            "The toilet is leaking",
            "The refrigerator is not cooling",
            "The washing machine does not work",
            "The shower is blocked",
            "The internet connection keeps dropping",
            "The dishwasher is not working",
            "The bathroom light is broken"
        ]
    },
    "Cleanliness": {
        "priority": "Medium",
        "messages": [
            "The apartment was not cleaned properly",
            "The bed sheets are dirty",
            "There is dust everywhere",
            "The bathroom needs cleaning",
            "The towels have stains",
            "There is rubbish in the kitchen",
            "The floor is dirty",
            "The dishes were not washed",
            "The carpet has stains",
            "The apartment smells unpleasant"
        ]
    },
    "Payment": {
        "priority": "Medium",
        "messages": [
            "I was charged twice",
            "Can I receive an invoice",
            "My payment was declined",
            "When will I receive my refund",
            "The amount charged is incorrect",
            "Can I pay by credit card",
            "I need a payment confirmation",
            "Why was I charged an additional fee",
            "My security deposit has not been returned",
            "Can you explain the total price"
        ]
    },
    "Reservation": {
        "priority": "Medium",
        "messages": [
            "Can I extend my reservation",
            "I would like to change my booking dates",
            "Can I cancel my reservation",
            "Is the apartment available next week",
            "I want to add another guest",
            "Can I book an additional night",
            "I need to modify my reservation",
            "Can I shorten my stay",
            "I booked the wrong dates",
            "Can I reserve another apartment"
        ]
    },
    "Complaint": {
        "priority": "Medium",
        "messages": [
            "I am disappointed with the service",
            "The apartment does not match the photos",
            "The neighbors are very noisy",
            "The customer service was unhelpful",
            "I am unhappy with my stay",
            "The apartment did not meet my expectations",
            "The description was misleading",
            "I want to make a formal complaint",
            "The staff was rude",
            "The quality of the accommodation is poor"
        ]
    },
    "General Inquiry": {
        "priority": "Low",
        "messages": [
            "What time is check-in",
            "What time is check-out",
            "Is parking available",
            "What is the Wi-Fi password",
            "Are pets allowed",
            "Is there a supermarket nearby",
            "Does the apartment have a balcony",
            "Where is the nearest restaurant",
            "Is smoking allowed",
            "Does the building have an elevator"
        ]
    }
}

prefixes = [
    "",
    "Hello, ",
    "Hi, ",
    "Good morning, ",
    "Good evening, "
]

suffixes = [
    "",
    ". Thank you",
    ". Please help",
    ". Can you assist me"
]

rows = []

for category, details in categories.items():
    for i, message in enumerate(details["messages"]):

        group_id = f"{category}_{i}"

        for prefix in prefixes:
            for suffix in suffixes:
                rows.append({
                    "message": prefix + message + suffix,
                    "category": category,
                    "priority": details["priority"],
                    "group_id": group_id
                })

random.shuffle(rows)

df = pd.DataFrame(rows)

Path("data").mkdir(exist_ok=True)

df.to_csv("data/guest_messages.csv", index=False)

print("Dataset successfully created!")
print("Total messages:", len(df))
print("\nCategory distribution:")
print(df["category"].value_counts())
print("\nDataset preview:")
print(df.head(10).to_string(index=False))