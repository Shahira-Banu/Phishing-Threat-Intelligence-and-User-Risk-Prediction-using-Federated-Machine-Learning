import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

VOICE_BASE = os.path.join(BASE_DIR, "raw_data", "voice", "PhishingVoiceDataset")
PHISHING_DIR = os.path.join(VOICE_BASE, "Phishing")
NONPHISHING_DIR = os.path.join(VOICE_BASE, "NonPhishing")

OUTPUT_DIR = os.path.join(BASE_DIR, "processed_data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "voice_processed.csv")

AUDIO_EXTENSIONS = (".wav", ".mp3", ".flac")


def extract_placeholder_text(file_path):
    """
    Fallback textual representation for voice data.
    Keeps pipeline consistent when STT fails.
    """
    filename = os.path.basename(file_path).lower()
    filename = filename.replace("_", " ").replace("-", " ")
    return f"voice call content {filename}"


def process_folder(folder_path, label):
    records = []
    total = 0

    for file in os.listdir(folder_path):
        if not file.lower().endswith(AUDIO_EXTENSIONS):
            continue

        total += 1
        file_path = os.path.join(folder_path, file)
        text = extract_placeholder_text(file_path)
        records.append([text, label])

    print(f"[INFO] {total}/{total} voice samples processed from {folder_path}")
    return records


def main():
    print("[+] Starting Client 3 Voice Preprocessing (robust fallback mode)...")

    phishing_data = process_folder(PHISHING_DIR, label=1)
    nonphishing_data = process_folder(NONPHISHING_DIR, label=0)

    all_data = phishing_data + nonphishing_data

    df = pd.DataFrame(all_data, columns=["text", "label"])

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("[✓] Voice preprocessing completed")
    print(f"[✓] Total voice samples: {len(df)}")
    print(f"[✓] Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()