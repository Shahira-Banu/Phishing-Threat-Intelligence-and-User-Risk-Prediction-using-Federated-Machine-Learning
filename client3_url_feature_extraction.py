import os
import re
import numpy as np
import pandas as pd
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INPUT_FILE = os.path.join(
    BASE_DIR, "processed_data", "url_processed.csv"
)

FEATURE_DIR = os.path.join(BASE_DIR, "features")
X_OUTPUT = os.path.join(FEATURE_DIR, "url_features.npy")
Y_OUTPUT = os.path.join(FEATURE_DIR, "url_labels.npy")


def has_ip_address(url):
    return 1 if re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", url) else 0


def extract_features(url):
    parsed = urlparse(url)

    return [
        len(url),
        url.count("."),
        sum(c.isdigit() for c in url),
        sum(url.count(c) for c in "@-_?=&"),
        has_ip_address(url),
        1 if parsed.scheme == "https" else 0,
        parsed.netloc.count(".")
    ]


def main():
    print("[+] Starting Client 3 URL Feature Extraction...")

    df = pd.read_csv(INPUT_FILE)

    X = df["url"].astype(str).apply(extract_features).tolist()
    y = df["label"].values

    os.makedirs(FEATURE_DIR, exist_ok=True)

    np.save(X_OUTPUT, np.array(X))
    np.save(Y_OUTPUT, y)

    print("[✓] URL feature extraction completed")
    print(f"[✓] Feature shape: {np.array(X).shape}")
    print(f"[✓] Saved to: {FEATURE_DIR}")


if __name__ == "__main__":
    main()