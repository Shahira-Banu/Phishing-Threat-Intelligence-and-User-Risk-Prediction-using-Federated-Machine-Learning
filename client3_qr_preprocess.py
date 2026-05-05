import os
import cv2
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

QR_BASE = os.path.join(BASE_DIR, "raw_data", "qr")
BENIGN_DIR = os.path.join(QR_BASE, "benign_qr_images_500")
MALICIOUS_DIR = os.path.join(QR_BASE, "malicious_qr_images_500")

OUTPUT_DIR = os.path.join(BASE_DIR, "processed_data")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "qr_processed.csv")

detector = cv2.QRCodeDetector()


def decode_qr(image_path):
    try:
        img = cv2.imread(image_path)
        if img is None:
            return None
        data, _, _ = detector.detectAndDecode(img)
        return data if data else None
    except Exception:
        return None


def process_folder(folder_path, label):
    records = []
    total = 0
    decoded = 0

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)
        if not os.path.isfile(file_path):
            continue

        total += 1
        content = decode_qr(file_path)
        if content:
            decoded += 1
            records.append([content, label])

    print(f"[INFO] {decoded}/{total} QR codes decoded from {folder_path}")
    return records


def main():
    print("[+] Starting Client 3 QR Preprocessing (OpenCV)...")

    benign_data = process_folder(BENIGN_DIR, label=0)
    malicious_data = process_folder(MALICIOUS_DIR, label=1)

    all_data = benign_data + malicious_data

    df = pd.DataFrame(all_data, columns=["decoded_text", "label"])

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("[✓] QR preprocessing completed")
    print(f"[✓] Total decoded QR samples: {len(df)}")
    print(f"[✓] Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()