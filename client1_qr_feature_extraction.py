import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("processed_data/qr_clean.csv")

X_text = df["URL"]
y = df["Label"]

vec = TfidfVectorizer(max_features=3000)
X = vec.fit_transform(X_text)

joblib.dump((X,y), "features/qr_features.pkl")
joblib.dump(vec, "features/qr_vectorizer.pkl")

print("✅ QR features extracted")
