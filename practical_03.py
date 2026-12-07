from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

sentence = input("Enter a sentence about sports or technology: ").strip()
if not sentence:
    raise SystemExit("Please enter a sentence.")

sports = [
    "Team wins the cricket match", "Cricket players train for the tournament",
    "Football team scores a goal", "The coach plans the cricket practice",
    "The football match ends in a draw", "The team wins a football tournament",
    "Cricket team picks new players", "The coach leads football practice",
    "Cricket players score runs in the match", "Football fans celebrate the goal",
]
technology = [
    "New software update fixes bugs", "The computer runs new software",
    "Engineers build a fast computer processor", "The hardware update improves speed",
    "Software engineers test the update", "The computer needs a new processor",
    "A new processor improves computer speed", "Engineers test the computer hardware",
    "The latest software update improves security", "New hardware helps the computer run faster",
]
texts = sports + technology
labels = ["sports"] * len(sports) + ["technology"] * len(technology)
train_x, test_x, train_y, test_y = train_test_split(
    texts, labels, test_size=0.4, random_state=42, stratify=labels
)

for representation, vectorizer in [
    ("Bag of Words", CountVectorizer()),
    ("TF-IDF", TfidfVectorizer()),
]:
    train_vectors = vectorizer.fit_transform(train_x)
    test_vectors = vectorizer.transform(test_x)
    user_vector = vectorizer.transform([sentence])
    feature_names = vectorizer.get_feature_names_out()
    print(f"\n{representation}:")
    print("Features in your sentence:", {
        feature_names[index]: round(float(value), 3)
        for index, value in zip(user_vector.indices, user_vector.data)
    })
    if not user_vector.nnz:
        print("No training vocabulary words found. Prediction skipped.")
    for model in [LogisticRegression(random_state=42), MultinomialNB()]:
        model.fit(train_vectors, train_y)
        predicted = model.predict(test_vectors)
        print(
            f"{type(model).__name__}: accuracy={accuracy_score(test_y, predicted):.3f}, "
            f"macro F1={f1_score(test_y, predicted, average='macro'):.3f}"
        )
        print("Confusion matrix (sports, technology):")
        print(confusion_matrix(test_y, predicted, labels=["sports", "technology"]))
        if user_vector.nnz:
            print("Your sentence:", model.predict(user_vector)[0])
