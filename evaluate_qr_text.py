import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load trained model & vectorizer
model = joblib.load("client2_model.pkl")
vectorizer = joblib.load("client2_vectorizer.pkl")

# Load QR dataset (correct path)
df = pd.read_csv("data/qr_clean.csv")

# Prepare data
X = df["URL"].astype(str)
y = df["Label"].map({"bad": 1, "good": 0})

# Transform
X_vec = vectorizer.transform(X)

# Predict
preds = model.predict(X_vec)

# Metrics
print("\n===== QR (TEXT) METRICS =====")
print("Accuracy :", accuracy_score(y, preds))
print("Precision:", precision_score(y, preds))
print("Recall   :", recall_score(y, preds))
print("F1-score :", f1_score(y, preds))