import os
import re
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SMS_DIR = os.path.join(BASE_DIR, "raw_data", "sms")

OUTPUT_DIR = os.path.join(BASE_DIR, "processed_data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "sms_processed.csv")


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def find_sms_csv(folder):
    for root, _, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(".csv"):
                return os.path.join(root, file)
    raise FileNotFoundError("No CSV file found anywhere in sms directory")

def main():
    print("[+] Starting Client 3 SMS Preprocessing...")

    sms_file = find_sms_csv(SMS_DIR)
    print(f"[INFO] Using SMS file: {sms_file}")

    df = pd.read_csv(sms_file)

    df.columns = [c.strip().lower() for c in df.columns]

    if "text" not in df.columns or "label" not in df.columns:
        raise ValueError("Expected 'text' and 'label' columns not found")

    df["text"] = df["text"].apply(clean_text)

    df["label"] = df["label"].apply(
        lambda x: 0 if str(x).lower() == "ham" else 1
    )

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df[["text", "label"]].to_csv(OUTPUT_FILE, index=False)

    print("[✓] SMS preprocessing completed")
    print(f"[✓] Total messages: {len(df)}")
    print(f"[✓] Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()