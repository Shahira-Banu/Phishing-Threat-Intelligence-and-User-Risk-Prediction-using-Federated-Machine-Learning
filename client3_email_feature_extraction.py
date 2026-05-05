import os
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(
    BASE_DIR, "processed_data", "email_processed.csv"
)

FEATURE_DIR = os.path.join(BASE_DIR, "features")
X_OUTPUT = os.path.join(FEATURE_DIR, "email_features.npy")
Y_OUTPUT = os.path.join(FEATURE_DIR, "email_labels.npy")


def main():
    print("[+] Starting Client 3 Email Feature Extraction...")

    df = pd.read_csv(INPUT_FILE)

    texts = df["text"].astype(str).tolist()
    labels = df["label"].values

    vectorizer = TfidfVectorizer(
        max_features=5000,
        stop_words="english"
    )

    X = vectorizer.fit_transform(texts)

    os.makedirs(FEATURE_DIR, exist_ok=True)

    np.save(X_OUTPUT, X.toarray())
    np.save(Y_OUTPUT, labels)

    print("[✓] Email feature extraction completed")
    print(f"[✓] Feature shape: {X.shape}")
    print(f"[✓] Saved to: {FEATURE_DIR}")


if __name__ == "__main__":
    main()