import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("civicpulse_cleaned_data.csv")

# 1. Complaints by Category
category_counts = df["CATEGORY"].value_counts()

category_counts.plot(
    kind="bar",
    title="Complaints by Category"
)

plt.xlabel("Category")
plt.ylabel("Number of Complaints")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("complaints_by_category.png")
plt.show()


# 2. Complaints by Status
status_counts = df["STATUS"].value_counts()

status_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    title="Complaint Status Distribution"
)

plt.ylabel("")
plt.savefig("complaints_by_status.png")
plt.show()


# 3. Complaints by Location
location_counts = df["LOCATION"].value_counts().head(10)

location_counts.plot(
    kind="bar",
    title="Top 10 Complaint Locations"
)

plt.xlabel("Location")
plt.ylabel("Number of Complaints")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("complaints_by_location.png")
plt.show()


print("All visualizations created successfully!")