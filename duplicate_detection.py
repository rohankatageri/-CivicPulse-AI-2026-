from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

complaints = [
    "There is a large pothole near MG Road",
    "Big pothole on MG Road causing traffic",
    "Garbage is overflowing near the market",
    "Waste is scattered near the market"
]

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform(complaints)

similarity_matrix = cosine_similarity(vectors)

print("Duplicate Complaint Detection Results")

threshold = 0.30

for i in range(len(complaints)):
    for j in range(i + 1, len(complaints)):

        score = similarity_matrix[i][j]

        print("\nComplaint 1:", complaints[i])
        print("Complaint 2:", complaints[j])
        print("Similarity:", round(score, 2))

        if score >= threshold:
            print("Possible Duplicate Complaint!")
        else:
            print("Different Complaints")