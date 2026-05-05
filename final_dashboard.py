import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt
from streamlit_autorefresh import st_autorefresh

st.set_page_config(layout="wide")

st.title("🛡️ Federated Phishing Threat Intelligence Dashboard")

API_URL = "http://127.0.0.1:9000/final_output"

# 🔥 AUTO REFRESH EVERY 3 SECONDS
st_autorefresh(interval=3000, key="datarefresh")

# ---------------- LOAD DATA ----------------
def load_data():
    try:
        r = requests.get(API_URL)
        data = r.json()
        return pd.DataFrame(data["DATA"])
    except:
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.warning("Waiting for live alerts from federated server...")
    st.stop()

# ---------------- METRICS ----------------
total_alerts = len(df)
high_risk = len(df[df["risk_level"] == "HIGH"])
clients_active = df["client"].nunique()

c1, c2, c3 = st.columns(3)
c1.metric("🚨 Total Alerts", total_alerts)
c2.metric("🔥 High Risk Alerts", high_risk)
c3.metric("👥 Clients Active", clients_active)

st.divider()

# ---------------- TABLE ----------------
st.subheader("📡 Live Threat Feed")
st.dataframe(df.sort_values("time", ascending=False), width="stretch")

# ---------------- VISUALS ----------------
st.subheader("📊 Risk Level Distribution")
fig1, ax1 = plt.subplots()
df["risk_level"].value_counts().plot(kind="bar", ax=ax1)
st.pyplot(fig1)

st.subheader("👤 Client Behaviour Analysis")
fig2, ax2 = plt.subplots()
df.groupby("client")["risk"].mean().plot(kind="bar", ax=ax2)
st.pyplot(fig2)

st.subheader("📡 Modality Behaviour Analysis")
fig3, ax3 = plt.subplots()
df.groupby("modality")["risk"].mean().plot(kind="bar", ax=ax3)
st.pyplot(fig3)

st.subheader("🧠 System Status")
st.json({
    "Total Alerts": total_alerts,
    "System": "Federated AI Threat Intelligence",
    "Mode": "Live Monitoring"
})
