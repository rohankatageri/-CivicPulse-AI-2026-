import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_csv("priority_training_data.csv")

# Create model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(df["description"], df["priority"])

# Save model
joblib.dump(model, "priority_model.pkl")

print("AI Priority Prediction Model trained successfully!")

# Test complaints
test_complaints = [
    "Dangerous deep pothole causing accidents",
    "Garbage overflowing near the market",
    "Small crack on the roadside"
]

predictions = model.predict(test_complaints)

for complaint, prediction in zip(test_complaints, predictions):
    print("\nComplaint:", complaint)
    print("Predicted Priority:", prediction)