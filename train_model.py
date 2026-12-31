import pandas as pd

data = {
    "description": [
        "There is a large pothole on the main road",
        "Road is damaged and vehicles are struggling",
        "Garbage is not collected for several days",
        "Waste is overflowing from the dustbin",
        "Water pipe is leaking near my house",
        "There is no water supply in our area",
        "Street light is not working",
        "Road lights are switched off at night",
        "Drainage water is overflowing",
        "Sewage water is blocking the road",
        "There is a big hole in the road",
        "Garbage is scattered near the school",
        "Water is leaking from the pipeline",
        "Streetlights are broken in our street",
        "Drain is blocked and causing bad smell"
    ],

    "category": [
        "Road",
        "Road",
        "Garbage",
        "Garbage",
        "Water",
        "Water",
        "Streetlight",
        "Streetlight",
        "Drainage",
        "Drainage",
        "Road",
        "Garbage",
        "Water",
        "Streetlight",
        "Drainage"
    ]
}

df = pd.DataFrame(data)

df.to_csv("complaint_training_data.csv", index=False)

print("AI training dataset created successfully!")
print(df.head())
print("\nTotal training records:", len(df))