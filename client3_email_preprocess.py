import os
import re
import pandas as pd

# Base paths (EXACTLY matching your structure)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HAM_DIR = os.path.join(
    BASE_DIR, "raw_data", "email", "20021010_easy_ham"
)
SPAM_DIR = os.path.join(
    BASE_DIR, "raw_data", "email", "20021010_spam"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "processed_data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "email_processed.csv")


def clean_email(text):
    # Remove email headers
    text = re.sub(r"^.*?\n\n", "", text, flags=re.S)

    # Remove HTML tags
    text = re.sub(r"<.*?>", " ", text)

    # Keep only alphabets
    text = re.sub(r"[^a-zA-Z]", " ", text)

    # Lowercase
    text = text.lower()

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


def load_emails(folder_path, label):
    data = []
    file_count = 0

    for root, _, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            file_count += 1

            try:
                with open(file_path, "r", encoding="latin-1", errors="ignore") as f:
                    content = f.read()
                    cleaned = clean_email(content)
                    if cleaned:
                        data.append([cleaned, label])
            except Exception:
                continue

    print(f"[INFO] Loaded {file_count} files from {folder_path}")
    return data

def main():
    print("[+] Starting Client 3 Email Preprocessing...")

    ham_data = load_emails(HAM_DIR, label=0)
    spam_data = load_emails(SPAM_DIR, label=1)

    all_data = ham_data + spam_data

    df = pd.DataFrame(all_data, columns=["text", "label"])

    # Create processed_data directory automatically
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"[✓] Email preprocessing completed")
    print(f"[✓] Total samples: {len(df)}")
    print(f"[✓] Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()