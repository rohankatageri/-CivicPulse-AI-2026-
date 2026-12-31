def recommend_department(category):

    departments = {
        "Road": "Road Maintenance Department",
        "Garbage": "Solid Waste Management Department",
        "Water": "Water Supply Department",
        "Streetlight": "Electrical Department",
        "Drainage": "Drainage Department"
    }

    return departments.get(
        category,
        "General Municipal Department"
    )


# Test complaints
categories = [
    "Road",
    "Garbage",
    "Water",
    "Streetlight",
    "Drainage"
]

print("CivicPulse AI - Department Recommendation")

for category in categories:

    department = recommend_department(category)

    print("\nComplaint Category:", category)
    print("Recommended Department:", department)