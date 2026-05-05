import pandas as pd
import joblib
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# =========================
# PATHS
# =========================
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "model"
MODEL_DIR.mkdir(exist_ok=True)

print("\n========== CLIENT-2 LOCAL TRAINING ==========")

# =====================================================
# METRIC FUNCTION
# =====================================================
def evaluate(name, y_test, preds):
    acc = accuracy_score(y_test, preds)
    prec = precision_score(y_test, preds, zero_division=0)
    rec = recall_score(y_test, preds, zero_division=0)
    f1 = f1_score(y_test, preds, zero_division=0)

    print(f"\n{name}")
    print(f"   Accuracy  : {acc:.4f}")
    print(f"   Precision : {prec:.4f}")
    print(f"   Recall    : {rec:.4f}")
    print(f"   F1 Score  : {f1:.4f}")
    print("-" * 40)

# =====================================================
# SMS
# =====================================================
def train_sms():
    path = DATA_DIR / "sms.csv"
    if not path.exists():
        print("⚠️ sms.csv not found — skipping SMS model")
        return

    df = pd.read_csv(path)
    df.columns = ["text", "label"]
    df["text"] = df["text"].astype(str)

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=0.2, random_state=42
    )

    vec = TfidfVectorizer(max_features=3000)
    X_train_vec = vec.fit_transform(X_train)
    X_test_vec = vec.transform(X_test)

    model = LogisticRegression(max_iter=500)
    model.fit(X_train_vec, y_train)

    preds = model.predict(X_test_vec)

    evaluate("📱 SMS Model", y_test, preds)

    joblib.dump(model, MODEL_DIR / "sms_model.pkl")
    joblib.dump(vec, MODEL_DIR / "sms_vectorizer.pkl")

# =====================================================
# EMAIL
# =====================================================
def train_email():
    path = DATA_DIR / "email.csv"
    if not path.exists():
        print("⚠️ email.csv not found — skipping Email model")
        return

    df = pd.read_csv(path)
    df.columns = ["text", "label"]
    df["text"] = df["text"].astype(str)

    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=0.2, random_state=42
    )

    vec = TfidfVectorizer(max_features=3000)
    X_train_vec = vec.fit_transform(X_train)
    X_test_vec = vec.transform(X_test)

    model = LogisticRegression(max_iter=500)
    model.fit(X_train_vec, y_train)

    preds = model.predict(X_test_vec)

    evaluate("📧 Email Model", y_test, preds)

    joblib.dump(model, MODEL_DIR / "email_model.pkl")
    joblib.dump(vec, MODEL_DIR / "email_vectorizer.pkl")

# =====================================================
# QR
# =====================================================
def train_qr():
    path = DATA_DIR / "qr_features.pkl"
    if not path.exists():
        print("⚠️ qr_features.pkl not found — skipping QR model")
        return

    X, y = joblib.load(path)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LogisticRegression(max_iter=500)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    evaluate("📷 QR Model", y_test, preds)

    joblib.dump(model, MODEL_DIR / "qr_model.pkl")

# =====================================================
# VOICE
# =====================================================
def train_voice():
    path = DATA_DIR / "voice_features.pkl"
    if not path.exists():
        print("⚠️ voice_features.pkl not found — skipping Voice model")
        return

    X, y = joblib.load(path)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LogisticRegression(max_iter=500)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    evaluate("🎤 Voice Model", y_test, preds)

    joblib.dump(model, MODEL_DIR / "voice_model.pkl")

# =====================================================
# RUN
# =====================================================
train_sms()
train_email()
train_qr()
train_voice()

print("\n✅ Client-2 training finished safely.")