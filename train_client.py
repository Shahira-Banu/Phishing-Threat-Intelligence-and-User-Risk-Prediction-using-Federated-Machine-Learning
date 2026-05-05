import pandas as pd
import re
from pathlib import Path
import numpy as np
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# =======================
# PATHS
# =======================
RAW_SMS_PATH = Path("Raw_data/sms/SMSSpamCollection")

RAW_URL_PHISH = Path("Raw_data/url/openphish_snapshot_2026_01_25.txt")
RAW_URL_FEED = Path("Raw_data/url/feed.txt")
RAW_URL_BENIGN = Path("Raw_data/url/benign_urls.txt")

RAW_EMAIL_PATH = Path("Raw_data/email/spambase.data")

PROCESSED = Path("processed_data")
FEATURES = Path("features")
MODELS = Path("model")

# =======================
# COMMON TEXT CLEANING
# =======================
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# =======================
# SMS
# =======================
def preprocess_sms():
    rows = []
    with open(RAW_SMS_PATH, encoding="utf-8") as f:
        for line in f:
            label, msg = line.split("\t", 1)
            rows.append([clean_text(msg), 1 if label == "spam" else 0])

    pd.DataFrame(rows, columns=["text", "label"]).to_csv(PROCESSED / "sms.csv", index=False)
    print("✅ SMS processed")

def extract_sms_features():
    df = pd.read_csv(PROCESSED / "sms.csv")

    df["text"] = df["text"].astype(str)
    df = df[df["text"].str.strip() != ""]
    df = df.dropna(subset=["text"])

    vec = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
    X = vec.fit_transform(df["text"]).toarray()
    y = df["label"].values

    np.savez(FEATURES / "sms_features.npz", X=X, y=y)
    print("✅ SMS features extracted")

def train_sms_model():
    data = np.load(FEATURES / "sms_features.npz")
    X, y = data["X"], data["y"]

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LogisticRegression(max_iter=1000)
    model.fit(Xtr, ytr)

    y_pred = model.predict(Xte)

    acc = accuracy_score(yte, y_pred)
    prec = precision_score(yte, y_pred, zero_division=0)
    rec = recall_score(yte, y_pred, zero_division=0)
    f1 = f1_score(yte, y_pred, zero_division=0)

    joblib.dump(model, MODELS / "sms_model.pkl")

    print("\n📱 SMS Model Performance:")
    print(f"   Accuracy  : {acc:.4f}")
    print(f"   Precision : {prec:.4f}")
    print(f"   Recall    : {rec:.4f}")
    print(f"   F1 Score  : {f1:.4f}")
    print("-" * 40)

# =======================
# URL
# =======================
def preprocess_urls():
    rows = []

    for line in open(RAW_URL_PHISH, encoding="utf-8"):
        rows.append([line.strip(), 1])

    for line in open(RAW_URL_FEED, encoding="utf-8"):
        rows.append([line.strip(), 1])

    for line in open(RAW_URL_BENIGN, encoding="utf-8"):
        rows.append([line.strip(), 0])

    pd.DataFrame(rows, columns=["url", "label"]).to_csv(PROCESSED / "url.csv", index=False)
    print("✅ URL processed")

def extract_url_features():
    df = pd.read_csv(PROCESSED / "url.csv")

    df["length"] = df["url"].str.len()
    df["dots"] = df["url"].str.count(".")
    df["has_at"] = df["url"].str.contains("@").astype(int)
    df["has_dash"] = df["url"].str.contains("-").astype(int)
    df["https"] = df["url"].str.startswith("https").astype(int)

    df[["length", "dots", "has_at", "has_dash", "https", "label"]].to_csv(
        FEATURES / "url_features.csv", index=False
    )

def train_url_model():
    df = pd.read_csv(FEATURES / "url_features.csv")
    X = df.drop("label", axis=1)
    y = df["label"]

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LogisticRegression(max_iter=1000)
    model.fit(Xtr, ytr)

    y_pred = model.predict(Xte)

    acc = accuracy_score(yte, y_pred)
    prec = precision_score(yte, y_pred, zero_division=0)
    rec = recall_score(yte, y_pred, zero_division=0)
    f1 = f1_score(yte, y_pred, zero_division=0)

    joblib.dump(model, MODELS / "url_model.pkl")

    print("\n🌐 URL Model Performance:")
    print(f"   Accuracy  : {acc:.4f}")
    print(f"   Precision : {prec:.4f}")
    print(f"   Recall    : {rec:.4f}")
    print(f"   F1 Score  : {f1:.4f}")
    print("-" * 40)

# =======================
# EMAIL (SPAMBASE)
# =======================
def preprocess_email():
    df = pd.read_csv(RAW_EMAIL_PATH, header=None)
    df.rename(columns={57: "label"}, inplace=True)
    df.to_csv(PROCESSED / "email.csv", index=False)
    print("✅ Email processed")

def extract_email_features():
    df = pd.read_csv(PROCESSED / "email.csv")
    X = df.drop("label", axis=1).values
    y = df["label"].values
    np.savez(FEATURES / "email_features.npz", X=X, y=y)

def train_email_model():
    data = np.load(FEATURES / "email_features.npz")
    X, y = data["X"], data["y"]

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    model = LogisticRegression(max_iter=1000)
    model.fit(Xtr, ytr)

    y_pred = model.predict(Xte)

    acc = accuracy_score(yte, y_pred)
    prec = precision_score(yte, y_pred, zero_division=0)
    rec = recall_score(yte, y_pred, zero_division=0)
    f1 = f1_score(yte, y_pred, zero_division=0)

    joblib.dump(model, MODELS / "email_model.pkl")

    print("\n📧 Email Model Performance:")
    print(f"   Accuracy  : {acc:.4f}")
    print(f"   Precision : {prec:.4f}")
    print(f"   Recall    : {rec:.4f}")
    print(f"   F1 Score  : {f1:.4f}")
    print("-" * 40)

# =======================
# MAIN
# =======================
if __name__ == "__main__":
    PROCESSED.mkdir(exist_ok=True)
    FEATURES.mkdir(exist_ok=True)
    MODELS.mkdir(exist_ok=True)

    preprocess_sms()
    extract_sms_features()
    train_sms_model()

    preprocess_urls()
    extract_url_features()
    train_url_model()

    preprocess_email()
    extract_email_features()
    train_email_model()