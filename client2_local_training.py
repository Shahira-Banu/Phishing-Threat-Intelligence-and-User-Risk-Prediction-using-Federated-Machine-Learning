import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load QR cleaned data
df = pd.read_csv("data/qr_clean.csv")

# Force column names
df.columns = ["url","label"]

vec = TfidfVectorizer(max_features=2000)
Xq = vec.fit_transform(df["url"])
yq = df["label"]

joblib.dump((Xq,yq),"features/qr_features.pkl")

# Load voice features
Xv,yv = joblib.load("features/voice_features.pkl")

qr = LogisticRegression(max_iter=300)
qr.fit(Xq,yq)

voice = LogisticRegression(max_iter=300)
voice.fit(Xv,yv)

joblib.dump(qr,"model/qr_model.pkl")
joblib.dump(voice,"model/voice_model.pkl")

print("✅ Client-2 QR + Voice models saved")
