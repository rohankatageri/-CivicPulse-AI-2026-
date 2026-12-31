import pandas as pd

new_data = {
    "description": [
        # Road
        "There is a deep pothole on the road",
        "Road surface is completely damaged",
        "Many potholes are causing traffic problems",
        "The road needs immediate repair",
        "Broken road near the bus stop",
        "Vehicles are struggling due to damaged roads",
        "There is a large crack in the road",
        "Road construction is incomplete",
        "Road has several dangerous holes",
        "The street surface is uneven",

        # Garbage
        "Garbage is lying on the roadside",
        "Dustbins are overflowing with waste",
        "Municipal workers have not collected garbage",
        "Bad smell is coming from accumulated waste",
        "Plastic waste is scattered everywhere",
        "Garbage is dumped near the park",
        "Waste collection has not happened",
        "The public dustbin is full",
        "Garbage is creating an unhygienic area",
        "Household waste is not being collected",

        # Water
        "There is a water pipeline leakage",
        "No drinking water is available",
        "Water supply is stopped in our street",
        "Clean water is not reaching our house",
        "A pipe is broken and water is flowing",
        "Water is being wasted due to leakage",
        "There is low water pressure",
        "The main water pipeline is damaged",
        "Water is leaking near the building",
        "Our area has a shortage of water",

        # Streetlight
        "Streetlight is not glowing at night",
        "The road is completely dark",
        "Electric street lamp is broken",
        "Street lights are not working",
        "No lighting on the main road",
        "Streetlight needs repair",
        "The lamp post is damaged",
        "Road lighting is unavailable",
        "The street light keeps switching off",
        "Darkness is causing problems at night",

        # Drainage
        "Drainage is blocked near my house",
        "Sewage water is overflowing",
        "Drain water is spreading on the road",
        "There is a blockage in the drainage pipe",
        "Bad smell is coming from the open drain",
        "Rainwater is not flowing through the drain",
        "The drainage system is damaged",
        "Wastewater is accumulating on the street",
        "Drainage water is entering houses",
        "The sewage line is blocked"
    ],

    "category": (
        ["Road"] * 10 +
        ["Garbage"] * 10 +
        ["Water"] * 10 +
        ["Streetlight"] * 10 +
        ["Drainage"] * 10
    )
}

new_df = pd.DataFrame(new_data)

old_df = pd.read_csv("complaint_training_data.csv")

combined_df = pd.concat([old_df, new_df], ignore_index=True)

combined_df = combined_df.drop_duplicates(
    subset=["description"]
)

combined_df.to_csv("complaint_training_data.csv", index=False)

print("Dataset expanded successfully!")
print("\nCategory-wise records:")
print(combined_df["category"].value_counts())
print("\nTotal records:", len(combined_df))