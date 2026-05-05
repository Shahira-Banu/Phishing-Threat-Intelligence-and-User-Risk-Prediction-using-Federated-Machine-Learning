from flask import Flask,render_template
import requests

app = Flask(__name__)

@app.route("/")
def home():
    try:
        users = requests.get("http://127.0.0.1:9000/dashboard").json()
        alerts = requests.get("http://127.0.0.1:9000/alerts").json()
    except:
        users = {}
        alerts = []

    return render_template("dashboard.html", users=users, alerts=alerts)

if __name__ == "__main__":
    app.run(debug=True)
