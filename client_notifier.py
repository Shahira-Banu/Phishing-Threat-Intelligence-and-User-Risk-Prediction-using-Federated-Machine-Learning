import requests
import time

SERVER_URL = "http://127.0.0.1:9000/final_output"

last_seen_index = 0


def generate_action(modality, risk):
    if risk >= 0.9:
        if modality == "sms":
            return "🚫 BLOCK SMS SENDER + ALERT USER"
        elif modality == "email":
            return "📧 QUARANTINE EMAIL + SECURITY WARNING"
        elif modality == "url":
            return "🌐 BLOCK URL ACCESS"
        elif modality == "qr":
            return "🔳 QR CODE MALICIOUS — ACCESS DENIED"
        elif modality == "voice":
            return "📞 VOICE SCAM DETECTED — CALL FLAGGED"
    elif risk >= 0.7:
        return "⚠️ MEDIUM RISK — MONITOR USER BEHAVIOUR"
    else:
        return None


def run_notifier():
    global last_seen_index

    print("\n🧠 REALISTIC FEDERATED AUTO RESPONSE ENGINE RUNNING...\n")

    while True:
        try:
            res = requests.get(SERVER_URL).json()
            data = res["DATA"]

            # Process only NEW records
            new_data = data[last_seen_index:]

            for row in new_data:
                action = generate_action(row["modality"], row["risk"])

                if action:
                    print("\n🚨 REAL-TIME PHISHING ALERT 🚨")
                    print("Client:", row["client"])
                    print("Modality:", row["modality"])
                    print("Risk:", row["risk"])
                    print("Level:", row["risk_level"])
                    print("Action:", action)
                    print("Time:", row["time"])

            last_seen_index = len(data)

        except Exception as e:
            print("Server not reachable:", e)

        time.sleep(5)


if __name__ == "__main__":
    run_notifier()
