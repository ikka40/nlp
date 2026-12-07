from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "A cricket match between India and Australia.",
    "A guide to Python programming and text processing.",
    "India wins the cricket series after the final match.",
    "A beginner guide to planting vegetables at home.",
    "Python tools for natural language processing.",
]

query = input("Enter a search query [python text processing]: ").strip()
query = query or "python text processing"
vectorizer = TfidfVectorizer(stop_words="english")
document_vectors = vectorizer.fit_transform(documents)
scores = cosine_similarity(vectorizer.transform([query]), document_vectors)[0]

ranked = sorted(range(len(documents)), key=lambda index: scores[index], reverse=True)
matches = [index for index in ranked if scores[index] > 0]
if not matches:
    print("No matching documents.")
for index in matches[:3]:
    print(f"Doc {index + 1} ({scores[index]:.3f}): {documents[index]}")
