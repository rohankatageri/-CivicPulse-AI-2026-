import pandas as pd

data = {
    "description": [
        # HIGH PRIORITY
        "Major water pipeline burst flooding the road",
        "Dangerous deep pothole causing accidents",
        "Sewage water entering residential houses",
        "Streetlight failure on a dangerous highway",
        "Severe drainage overflow causing flooding",
        "Large road collapse creating danger",
        "Water leakage flooding nearby buildings",
        "Open manhole creating accident risk",
        "Major garbage fire near residential area",
        "Broken electric streetlight wires creating danger",

        # MEDIUM PRIORITY
        "Garbage overflowing near the market",
        "Drainage blocked near my house",
        "Water supply is irregular",
        "Several potholes on the road",
        "Streetlight not working in residential street",
        "Garbage not collected for three days",
        "Drain water accumulating near the park",
        "Water pipe leaking slowly",
        "Road surface is damaged",
        "Streetlight flickering at night",

        # LOW PRIORITY
        "Small crack on the roadside",
        "Minor garbage left near dustbin",
        "Streetlight needs routine maintenance",
        "Small water leakage from tap",
        "Minor drainage smell",
        "Dustbin needs cleaning",
        "Small road surface damage",
        "One streetlight has low brightness",
        "Minor water supply issue",
        "Small amount of rainwater near drain"
    ],

    "priority": (
        ["High"] * 10 +
        ["Medium"] * 10 +
        ["Low"] * 10
    )
}

df = pd.DataFrame(data)

df.to_csv("priority_training_data.csv", index=False)

print("Priority training dataset created successfully!")
print(df["priority"].value_counts())
print("Total records:", len(df))