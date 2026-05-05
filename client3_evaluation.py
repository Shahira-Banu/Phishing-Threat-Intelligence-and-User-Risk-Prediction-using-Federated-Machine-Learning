import os
import numpy as np
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FEATURE_DIR = os.path.join(BASE_DIR, "features")
MODEL_DIR = os.path.join(BASE_DIR, "model")
PROCESSED_DIR = os.path.join(BASE_DIR, "processed_data")

def print_metrics(y_true, y_pred):
    acc = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, zero_division=0)
    recall = recall_score(y_true, y_pred, zero_division=0)
    f1 = f1_score(y_true, y_pred, zero_division=0)

    print(f"Accuracy  : {acc:.4f}")
    print(f"Precision : {precision:.4f}")
    print(f"Recall    : {recall:.4f}")
    print(f"F1-Score  : {f1:.4f}")

# ================= EMAIL =================
def evaluate_email():
    print("\n🔍 Evaluating Client 3 - EMAIL Model")
    print("-" * 50)

    X = np.load(os.path.join(FEATURE_DIR, "email_features.npy"))
    y = np.load(os.path.join(FEATURE_DIR, "email_labels.npy"))

    model = joblib.load(os.path.join(MODEL_DIR, "email_model.pkl"))

    y_pred = model.predict(X)
    print_metrics(y, y_pred)

# ================= SMS =================
def evaluate_sms():
    print("\n🔍 Evaluating Client 3 - SMS Model")
    print("-" * 50)

    X = np.load(os.path.join(FEATURE_DIR, "sms_features.npy"))
    y = np.load(os.path.join(FEATURE_DIR, "sms_labels.npy"))

    model = joblib.load(os.path.join(MODEL_DIR, "sms_model.pkl"))

    y_pred = model.predict(X)
    print_metrics(y, y_pred)

# ================= URL =================
def evaluate_url():
    print("\n🔍 Evaluating Client 3 - URL Model")
    print("-" * 50)

    # Load processed CSV
    df = pd.read_csv(os.path.join(PROCESSED_DIR, "url_processed.csv"))

    # IMPORTANT: adjust column name if needed
    # If your column is not 'url', change it here.
    texts = df["url"].astype(str).tolist()
    labels = df["label"].values

    # Load SAME vectorizer used during training
    vectorizer = joblib.load(os.path.join(MODEL_DIR, "url_vectorizer.pkl"))

    X = vectorizer.transform(texts)

    model = joblib.load(os.path.join(MODEL_DIR, "url_model.pkl"))

    y_pred = model.predict(X)
    print_metrics(labels, y_pred)

# ================= QR =================
def evaluate_qr():
    print("\n🔍 Evaluating Client 3 - QR Model")
    print("-" * 50)

    X = np.load(os.path.join(FEATURE_DIR, "qr_features.npy"))
    y = np.load(os.path.join(FEATURE_DIR, "qr_labels.npy"))

    model = joblib.load(os.path.join(MODEL_DIR, "qr_model.pkl"))

    y_pred = model.predict(X)
    print_metrics(y, y_pred)

# ================= VOICE =================
def evaluate_voice():
    print("\n🔍 Evaluating Client 3 - Voice Model")
    print("-" * 50)

    X = np.load(os.path.join(FEATURE_DIR, "voice_features.npy"))
    y = np.load(os.path.join(FEATURE_DIR, "voice_labels.npy"))

    model = joblib.load(os.path.join(MODEL_DIR, "voice_model.pkl"))

    y_pred = model.predict(X)
    print_metrics(y, y_pred)

# ================= MAIN =================
def main():
    print("\n========== CLIENT 3 MODEL EVALUATION ==========")

    evaluate_email()
    evaluate_sms()
    evaluate_url()
    evaluate_qr()
    evaluate_voice()

    print("\n✅ Evaluation Completed Successfully")

if __name__ == "__main__":
    main()