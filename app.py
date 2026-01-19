import streamlit as st
import pandas as pd
import numpy as np
import time
import matplotlib.pyplot as plt
from datetime import datetime

from preprocess import load_and_preprocess
from model import train_models
from risk_engine import calculate_risk
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CIRA – Cyber Risk Assessment",
    layout="wide"
)

st.title("🔐 CIRA – Cyber Intelligent Risk Assessment System")

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ System Controls")
live_mode = st.sidebar.toggle("Enable Real-Time Simulation")

uploaded_file = st.file_uploader(
    "📂 Upload IIoT CSV Dataset",
    type=["csv"]
)

# ---------------- MAIN LOGIC ----------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df.to_csv("data/temp.csv", index=False)

    X, y, raw_df = load_and_preprocess("data/temp.csv")
    anomaly_model, clf_model = train_models(X, y)

    threat_prob = clf_model.predict_proba(X)[:, 1]

    if "timestamp" not in raw_df.columns:
        raw_df["timestamp"] = datetime.now()

    # ---------------- REAL-TIME SIMULATION ----------------
    attack_phase = "Normal Activity"

    if live_mode:
        st.warning("🔴 Real-Time IIoT Cyber Simulation Active")

        new_row = raw_df.sample(1).copy()
        escalation = np.random.choice(
            ["NORMAL", "DOS", "RANSOMWARE"],
            p=[0.6, 0.25, 0.15]
        )

        if escalation == "DOS":
            attack_phase = "DoS Attack"
            new_row["network_traffic"] += np.random.randint(200, 400)
            new_row["cpu_usage"] += np.random.randint(15, 30)
            new_row["failed_logins"] += np.random.randint(1, 3)

        elif escalation == "RANSOMWARE":
            attack_phase = "Ransomware"
            new_row["cpu_usage"] += np.random.randint(30, 50)
            new_row["failed_logins"] += np.random.randint(3, 6)

        new_row["timestamp"] = datetime.now()
        raw_df = pd.concat([raw_df, new_row], ignore_index=True)
        time.sleep(1)

    # ---------------- RISK SCORING ----------------
    criticality_map = {"D1": 1, "D2": 2, "D3": 3}

    risk_scores = []
    risk_levels = []

    for i in range(len(raw_df)):
        device = raw_df.iloc[i]["device_id"]
        asset_criticality = criticality_map.get(device, 3)

        score, level = calculate_risk(
            threat_prob[i % len(threat_prob)],
            asset_criticality,
            impact=2
        )

        risk_scores.append(score)
        risk_levels.append(level)

    raw_df["Risk_Score"] = risk_scores
    raw_df["Risk_Level"] = risk_levels

    # ---------------- RESULTS TABLE ----------------
    st.subheader("📊 Risk Assessment Results")
    st.dataframe(raw_df.tail(50), use_container_width=True)

    # ---------------- ALERT SYSTEM ----------------
    high_risk_count = raw_df[raw_df["Risk_Level"] == "HIGH"].shape[0]

    if high_risk_count > 5:
        st.error(f"🚨 SECURITY ALERT: {high_risk_count} HIGH-RISK events detected!")
    else:
        st.success("✅ System operating within safe limits")

    # ---------------- ATTACK PHASE ----------------
    st.subheader("⚔️ Current Attack Phase")
    st.metric("Detected Phase", attack_phase)

    # ---------------- MITIGATION SUGGESTIONS ----------------
    st.subheader("🛡️ Recommended Mitigation Actions")

    if attack_phase == "DoS Attack":
        st.warning(
            "• Enable rate limiting\n"
            "• Block malicious IPs\n"
            "• Activate traffic filtering"
        )
    elif attack_phase == "Ransomware":
        st.error(
            "• Isolate infected devices\n"
            "• Disable compromised accounts\n"
            "• Restore from backups"
        )
    else:
        st.success(
            "• Continue monitoring\n"
            "• Apply regular security patches"
        )

    # ---------------- TIME-SERIES GRAPH ----------------
    st.subheader("📈 Risk Trend Over Time")

    raw_df["time_index"] = range(len(raw_df))
    fig, ax = plt.subplots()
    ax.plot(raw_df["time_index"], raw_df["Risk_Score"], color="red")
    ax.set_xlabel("Time")
    ax.set_ylabel("Risk Score")
    st.pyplot(fig)

    # ---------------- MODEL PERFORMANCE ----------------
    y_pred = clf_model.predict(X)
    accuracy = accuracy_score(y, y_pred)

    st.subheader("🧠 Model Performance")
    st.metric("Classification Accuracy", f"{accuracy * 100:.2f}%")

    # ---------------- CONFUSION MATRIX ----------------
    st.subheader("🧠 Confusion Matrix")

    cm = confusion_matrix(y, y_pred, labels=[0, 1])
    fig2, ax2 = plt.subplots()

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=["Normal", "Attack"]
    )
    disp.plot(ax=ax2, cmap="Blues")
    st.pyplot(fig2)

    # ---------------- RISK DISTRIBUTION ----------------
    st.subheader("📊 Risk Distribution")
    st.bar_chart(raw_df["Risk_Level"].value_counts())

else:
    st.info("⬆️ Upload a CSV file to start the cyber risk assessment")
