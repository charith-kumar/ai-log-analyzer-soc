import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import time

# ---- PAGE CONFIG ----
st.set_page_config(page_title="AI SOC Dashboard", layout="wide")

st.title("🚨 AI Log Analyzer - SOC Dashboard")
st.markdown("---")

# ---- Severity Color ----
def highlight_severity(val):
    if val == "High":
        return "background-color: red; color: white"
    elif val == "Medium":
        return "background-color: orange; color: black"
    elif val == "Low":
        return "background-color: lightgreen; color: black"
    return ""

# ---- AUTO REFRESH CONTROL ----
REFRESH_INTERVAL = 5  # seconds

try:
    # ---- Fetch live alerts ----
    response = requests.get("http://127.0.0.1:5000/analyze")
    data = response.json()

    # ---- Fetch history ----
    history_response = requests.get("http://127.0.0.1:5000/history")
    history_data = history_response.json()

    # =======================
    # LIVE ALERTS SECTION
    # =======================
    if len(data) == 0:
        st.warning("⏳ No alerts detected")
    else:
        df = pd.DataFrame(data)

        # ---- KPI ALERT CARDS ----
        col1, col2, col3 = st.columns(3)

        col1.metric("🔴 High Alerts", len(df[df["severity"] == "High"]))
        col2.metric("🟠 Medium Alerts", len(df[df["severity"] == "Medium"]))
        col3.metric("🟢 Low Alerts", len(df[df["severity"] == "Low"]))

        st.markdown("---")

        # ---- Styled Table (FIXED) ----
        styled_df = df.style.map(highlight_severity, subset=["severity"])
        st.write("### 🚨 Live Alerts")
        st.write(styled_df)

    # =======================
    # TIMELINE GRAPH
    # =======================
    if len(history_data) > 0:
        history_df = pd.DataFrame(history_data)

        st.markdown("---")
        st.subheader("📈 Attack Timeline")

        timeline = history_df["hour"].value_counts().sort_index()

        fig = plt.figure()
        timeline.plot(kind="line", marker='o')

        plt.title("Attack Activity Over Time")
        plt.xlabel("Hour")
        plt.ylabel("Number of Alerts")

        st.pyplot(fig)

        # =======================
        # HISTORY TABLE
        # =======================
        st.subheader("🗂 Alert History (Last 20)")

        styled_history = history_df.tail(20).style.map(
            highlight_severity, subset=["severity"]
        )

        st.write(styled_history)

except requests.exceptions.ConnectionError:
    st.error("❌ Backend server is not running")

except Exception as e:
    st.error(f"Error: {e}")

# ---- AUTO REFRESH ----
time.sleep(REFRESH_INTERVAL)
st.rerun()