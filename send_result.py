import requests
import random
import time

CLIENT_NAME = "client1"   # change for client2 / client3

MODALITIES = ["sms","email","url","voice","qr"]

while True:

    modality = random.choice(MODALITIES)

    risk_value = round(random.uniform(0.85,0.98),2)


    data = {
        "client": CLIENT_NAME,
        "risk": risk_value,
        "modality": modality
    }

    try:
        r = requests.post("http://127.0.0.1:9000/receive", json=data)
        print("Sent:", data)
    except:
        print("Server not reachable")

    time.sleep(2)
