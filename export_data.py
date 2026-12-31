import pandas as pd
from database import get_connection

print("Connecting to CivicPulse AI Database...")

connection = get_connection()

query = """
SELECT
    Complaint_ID,
    Citizen_Name,
    Category,
    Location,
    Description,
    Status,
    Created_At
FROM Complaints
ORDER BY Complaint_ID
"""

df = pd.read_sql(query, connection)

connection.close()

# Export data to CSV
df.to_csv("civicpulse_complaints.csv", index=False)

print("\nData extraction successful!")

print("Total Complaints:", len(df))

print("\nDataset Preview:")
print(df.head())

print("\nCSV file created: civicpulse_complaints.csv")