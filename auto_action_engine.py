import requests
import time

THREAT_SERVER = "http://127.0.0.1:9000"

def decide_action(modality, risk):

    if risk >= 0.85:

        if modality == "sms":
            return "BLOCK SENDER"

        elif modality == "email":
            return "QUARANTINE EMAIL"

        elif modality == "url":
            return "SANDBOX SCAN"

        elif modality == "qr":
            return "DISABLE QR LINK"

        elif modality == "voice":
            return "VOICE SPOOF ALERT"

    elif risk >= 0.60:
        return "MONITOR CLOSELY"

    else:
        return "NORMAL"

def run_auto_engine():

    print("\n=== AUTO RESPONSE ENGINE STARTED ===\n")

    while True:

        try:
            res = requests.get(f"{THREAT_SERVER}/alerts")
            alerts = res.json()

        except:
            print("Threat server not reachable")
            time.sleep(3)
            continue

        for alert in alerts:

            client = alert.get("client")
            risk = alert.get("risk")
            modality = alert.get("modality","unknown")

            action = decide_action(modality, risk)

            print(
                f"[AUTO ACTION] {client} | {modality.upper()} | "
                f"Risk:{risk} → {action}"
            )

        time.sleep(5)

if __name__ == "__main__":
    run_auto_engine()
