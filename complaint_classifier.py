import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# Load training dataset
df = pd.read_csv("complaint_training_data.csv")

# Create AI model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(df["description"], df["category"])

# Save trained model
joblib.dump(model, "complaint_model.pkl")

print("AI Complaint Classification Model trained successfully!")

# Test model
test_complaints = [
    "There is a deep pothole on the road",
    "Road surface is completely damaged",
    "Garbage is overflowing on the road",
    "Water pipe is leaking",
    "Streetlight is not glowing at night",
    "Drainage is blocked near my house"
]
predictions = model.predict(test_complaints)

for complaint, prediction in zip(test_complaints, predictions):
    print("\nComplaint:", complaint)
    print("Predicted Category:", prediction)