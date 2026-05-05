import os
import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

csv = [f for f in os.listdir("data") if "url" in f.lower()][0]

df = pd.read_csv("data/" + csv)
df = df.iloc[:, :2]
df.columns = ["text","label"]

vec = TfidfVectorizer(max_features=2000)
X = vec.fit_transform(df["text"])
y = df["label"]

model = LogisticRegression(max_iter=300)
model.fit(X,y)

joblib.dump(model,"model/url_model.pkl")
joblib.dump(vec,"model/url_vectorizer.pkl")

print("✅ Client-2 URL model saved")
