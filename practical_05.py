from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import silhouette_score

documents = [
    "Cricket team wins the match",
    "Players win a cricket tournament",
    "Cricket players train for the match",
    "Python code processes text data",
    "Python code helps analyze data",
    "Python tools handle text data",
    "Garden plants need water",
    "Water and sunlight help garden plants",
    "Garden plants grow with sunlight",
]
vectors = TfidfVectorizer(stop_words="english").fit_transform(documents)
for model in [
    KMeans(n_clusters=3, random_state=42, n_init=10),
    AgglomerativeClustering(n_clusters=3, linkage="average", metric="cosine"),
]:
    features = vectors.toarray()
    labels = model.fit_predict(features)
    print(f"\n{type(model).__name__} | cosine silhouette: "
          f"{silhouette_score(features, labels, metric='cosine'):.3f}")
    for cluster in sorted(set(labels)):
        print(f"Cluster {cluster + 1}:")
        for document, label in zip(documents, labels):
            if label == cluster:
                print(" ", document)
