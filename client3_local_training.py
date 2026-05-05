import os
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FEATURE_DIR = os.path.join(BASE_DIR, "features")
MODEL_DIR = os.path.join(BASE_DIR, "model")

os.makedirs(MODEL_DIR, exist_ok=True)


def train_and_save(X, y, model_name):
    unique_classes = np.unique(y)

    if len(unique_classes) < 2:
        print(f"[!] Skipping {model_name} — only one class present: {unique_classes}")
        return

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    preds = model.predict(X)
    acc = accuracy_score(y, preds)

    model_path = os.path.join(MODEL_DIR, model_name)
    joblib.dump(model, model_path)

    print(f"[✓] {model_name} trained | Accuracy: {acc:.4f}")


def main():
    print("[+] Starting Client 3 Local Model Training...")

    datasets = {
        "client3_email_model.pkl": (
            "email_features.npy", "email_labels.npy"
        ),
        "client3_sms_model.pkl": (
            "sms_features.npy", "sms_labels.npy"
        ),
        "client3_voice_model.pkl": (
            "voice_features.npy", "voice_labels.npy"
        ),
        "client3_qr_model.pkl": (
            "qr_features.npy", "qr_labels.npy"
        ),
        "client3_url_model.pkl": (
            "url_features.npy", "url_labels.npy"
        ),
    }

    for model_name, (x_file, y_file) in datasets.items():
        print(f"\n[+] Training {model_name}...")

        X = np.load(os.path.join(FEATURE_DIR, x_file))
        y = np.load(os.path.join(FEATURE_DIR, y_file))

        train_and_save(X, y, model_name)

    print("\n[✓] Client 3 Local Training Completed")


if __name__ == "__main__":
    main()