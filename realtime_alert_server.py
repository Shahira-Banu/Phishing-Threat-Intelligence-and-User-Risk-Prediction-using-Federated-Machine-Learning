from flask import Flask
from flask_socketio import SocketIO
import random
import time
from datetime import datetime
import threading
import yagmail

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

clients = ["client1", "client2", "client3"]
modalities = ["sms", "email", "url", "voice", "qr"]

# 🔥 EMAIL FUNCTION
def send_alert_email(client, modality, risk):
    try:
        yag = yagmail.SMTP(
            user="banushahira747@gmail.com",
            password="YOUR_APP_PASSWORD"   # ❗ MUST BE APP PASSWORD
        )

        subject = f"🚨 {client.upper()} SECURITY ALERT"

        body = f"""
SECURITY ALERT

Client: {client}
Modality: {modality}
Risk Level: {risk}

This is a real phishing detection alert.

Do not interact with suspicious content.

— Security Monitoring System
"""

        yag.send(
            to="banushahira747@gmail.com",
            subject=subject,
            contents=body
        )

        print("✅ Email sent successfully")

    except Exception as e:
        print("❌ Email error:", e)


# 🔥 ALERT GENERATOR
def generate_alert():
    client = random.choice(clients)
    modality = random.choice(modalities)
    risk_value = random.random()

    if risk_value > 0.8:
        risk = "HIGH"
    elif risk_value > 0.5:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "client": client,
        "modality": modality,
        "risk_level": risk,
        "time": datetime.now().strftime("%I:%M %p")
    }


# 🔥 BACKGROUND PROCESS
def background_alerts():
    while True:
        time.sleep(5)

        alert = generate_alert()
        print("📡 Sending:", alert)

        # Send to frontend
        socketio.emit("security_alert", alert)

        # Send real email
        send_alert_email(
            alert["client"],
            alert["modality"],
            alert["risk_level"]
        )


@socketio.on("connect")
def connected():
    print("🔗 Client Connected")


# 🔥 RUN SERVER
if __name__ == "__main__":
    thread = threading.Thread(target=background_alerts)
    thread.daemon = True
    thread.start()

    socketio.run(app, host="0.0.0.0", port=5000)