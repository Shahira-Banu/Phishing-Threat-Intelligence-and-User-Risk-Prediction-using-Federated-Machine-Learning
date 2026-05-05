import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

URL_FILE = os.path.join(
    BASE_DIR, "raw_data", "url", "URL phishing.txt"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "processed_data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "url_processed.csv")


def main():
    print("[+] Starting Client 3 URL Preprocessing...")

    with open(URL_FILE, "r", encoding="utf-8", errors="ignore") as f:
        urls = [line.strip() for line in f if line.strip()]

    df = pd.DataFrame(urls, columns=["url"])
    df["label"] = 1  # phishing

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"[✓] URL preprocessing completed")
    print(f"[✓] Total URLs: {len(df)}")
    print(f"[✓] Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
    