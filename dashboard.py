import streamlit as st
import requests
import pandas as pd

st.set_page_config(layout="wide")
st.title("Federated Phishing Threat Intelligence Dashboard")

SERVER_URL = "http://127.0.0.1:9000/final_output"

try:
    response = requests.get(SERVER_URL)
    data = response.json()
except:
    st.error("Threat Intelligence Server not responding")
    st.stop()

# ---- SUMMARY TABLE ----
st.subheader("Client Risk Overview")

summary = data["SUMMARY"]
df = pd.DataFrame(summary)

st.dataframe(df, use_container_width=True)

# ---- RISK VISUALIZATION ----
st.subheader("Client Risk Visualization")

chart_df = df[["client", "latest_risk"]]
chart_df = chart_df.set_index("client")

st.bar_chart(chart_df)

# ---- CRITICAL ALERTS ----
st.subheader("Critical Alerts")

alerts = data["CRITICAL_ALERTS"]

if len(alerts) == 0:
    st.success("No critical alerts detected")
else:
    alert_df = pd.DataFrame(alerts)
    st.dataframe(alert_df, use_container_width=True)

# ---- SYSTEM STATUS ----
st.subheader("System Status")
st.json({
    "Total Clients": data["TOTAL_CLIENTS"],
    "System": data["SYSTEM"]
})
