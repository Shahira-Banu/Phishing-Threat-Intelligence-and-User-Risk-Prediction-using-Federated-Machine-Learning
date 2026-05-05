from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

GLOBAL_DATA = []

# ---------- ACTION ENGINE ----------
def generate_action(modality, risk):
    if risk >= 0.95:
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

    if risk >= 0.85:
        return "⚠️ MEDIUM RISK — MONITOR USER BEHAVIOUR"

    return "✅ LOW RISK — NORMAL ACTIVITY"


# ---------- RECEIVE CLIENT DATA ----------
@app.route("/receive", methods=["POST"])
def receive():
    data = request.json

    client = data.get("client")
    modality = data.get("modality")
    risk = float(data.get("risk"))

    if risk >= 0.85:
        level = "HIGH"
    elif risk >= 0.6:
        level = "MEDIUM"
    else:
        level = "LOW"

    action = generate_action(modality, risk)

    record = {
        "client": client,
        "modality": modality,
        "risk": risk,
        "risk_level": level,
        "action": action,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    GLOBAL_DATA.append(record)

    print("ALERT RECEIVED:", record)

    return jsonify({"status": "ok"})


# ---------- FRONTEND API ----------
@app.route("/final_output")
def final_output():
    return jsonify({
        "DATA": GLOBAL_DATA,
        "TOTAL_RECORDS": len(GLOBAL_DATA),
        "SYSTEM": "Federated Phishing Threat Intelligence"
    })


if __name__ == "__main__":
    app.run(port=9000, debug=True)
