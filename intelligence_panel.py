import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt
from streamlit_autorefresh import st_autorefresh

st.set_page_config(layout="wide")

API_URL = "http://127.0.0.1:9000/final_output"

st.title("🧠 Federated Phishing Intelligence Control Panel")

# AUTO REFRESH LIVE DATA
st_autorefresh(interval=3000, key="live_refresh")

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
    st.warning("Waiting for federated threat data...")
    st.stop()

# ---------------- GLOBAL OVERVIEW ----------------
st.subheader("🌐 System Overview")

col1,col2,col3 = st.columns(3)

col1.metric("Total Threat Events", len(df))
col2.metric("High Risk Events", len(df[df["risk_level"]=="HIGH"]))
col3.metric("Active Clients", df["client"].nunique())

st.divider()

# ---------------- CLIENT BEHAVIOURAL INTELLIGENCE ----------------
st.subheader("👤 Client Behavioural Intelligence")

clients = df["client"].unique()

for client in clients:

    client_data = df[df["client"]==client]

    avg_risk = round(client_data["risk"].mean(),2)
    high_count = len(client_data[client_data["risk_level"]=="HIGH"])

    # Determine dominant attack type
    dominant_modality = client_data["modality"].value_counts().idxmax()

    # Predict next risk escalation
    if avg_risk > 0.9:
        behaviour = "🔴 EXTREME RISK — Client Behaviour Escalating"
    elif avg_risk > 0.75:
        behaviour = "🟠 HIGH EXPOSURE — Monitor Closely"
    else:
        behaviour = "🟢 STABLE"

    with st.container():
        st.markdown(f"### 🧑 {client.upper()}")

        c1,c2,c3 = st.columns(3)
        c1.metric("Average Risk", avg_risk)
        c2.metric("High Threat Count", high_count)
        c3.metric("Dominant Attack", dominant_modality.upper())

        st.info(behaviour)

        # CLIENT ACKNOWLEDGEMENT ACTIONS
        if dominant_modality=="sms":
            st.error("🚫 SMS Threat Response → Sender Blocked + User Alert Sent")

        elif dominant_modality=="email":
            st.error("📧 Email Quarantine Activated + Security Warning Issued")

        elif dominant_modality=="url":
            st.error("🌐 Malicious URL Access Blocked")

        elif dominant_modality=="voice":
            st.error("📞 Voice Scam Detection → Call Flagged")

        elif dominant_modality=="qr":
            st.error("🔳 QR Code Threat → Access Denied")

        st.divider()

# ---------------- LIVE THREAT STREAM ----------------
st.subheader("📡 Real-Time Threat Stream")

st.dataframe(
    df.sort_values("time",ascending=False),
    width="stretch"
)

# ---------------- VISUAL ANALYTICS ----------------
st.subheader("🔥 Threat Distribution")

fig1,ax1 = plt.subplots()
df["risk_level"].value_counts().plot(kind="bar",ax=ax1)
st.pyplot(fig1)

st.subheader("📊 Client Exposure Analysis")

fig2,ax2 = plt.subplots()
df.groupby("client")["risk"].mean().plot(kind="bar",ax=ax2)
st.pyplot(fig2)

st.subheader("📡 Modality Risk Behaviour")

fig3,ax3 = plt.subplots()
df.groupby("modality")["risk"].mean().plot(kind="bar",ax=ax3)
st.pyplot(fig3)
