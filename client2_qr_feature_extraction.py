import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

df=pd.read_csv("data/qr_clean.csv")

vec=TfidfVectorizer(max_features=2000)
X=vec.fit_transform(df["url"])
y=df["label"]

joblib.dump((X,y),"features/qr_features.pkl")
joblib.dump(vec,"features/qr_vectorizer.pkl")

print("QR features done")
