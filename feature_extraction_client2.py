from sklearn.feature_extraction.text import TfidfVectorizer

def extract_text_features(texts, max_features=5000):
    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        max_features=max_features
    )
    X = vectorizer.fit_transform(texts)
    return X, vectorizer