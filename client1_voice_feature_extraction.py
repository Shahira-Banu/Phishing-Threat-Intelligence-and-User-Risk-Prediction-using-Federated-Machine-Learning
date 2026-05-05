import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

# Load cleaned voice text
df = pd.read_csv("processed_data/voice_clean.csv")

# TF-IDF features
vectorizer = TfidfVectorizer(max_features=3000)
X = vectorizer.fit_transform(df["text"])
y = df["label"]

# Save features + vectorizer
joblib.dump((X, y), "features/voice_features.pkl")
joblib.dump(vectorizer, "features/voice_vectorizer.pkl")

print("✅ Voice features extracted")
