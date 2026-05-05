import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import os

csv = [f for f in os.listdir("data") if f.endswith(".csv")][0]

df = pd.read_csv("data/" + csv)
df = df.iloc[:, :2]
df.columns = ["text","label"]

modalities = ["sms","email","url"]

for m in modalities:
    vec = TfidfVectorizer(max_features=3000)
    X = vec.fit_transform(df["text"])
    y = df["label"]

    model = LogisticRegression(max_iter=300)
    model.fit(X,y)

    joblib.dump(model,f"model/{m}_model.pkl")
    joblib.dump(vec,f"model/{m}_vectorizer.pkl")

    print(f"{m} model saved")

print("All Client-2 modality models created")
