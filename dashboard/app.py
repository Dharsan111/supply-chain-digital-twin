import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Supply Chain Digital Twin", layout="wide")

st.title("🚀 Supply Chain Digital Twin Dashboard")

file_path = os.path.join("outputs", "simulation_results.csv")

if not os.path.exists(file_path):
    st.error("❌ Run simulation first!")
    st.stop()

df = pd.read_csv(file_path)

# =========================
# KPIs
# =========================
st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", len(df))
col2.metric("On-Time Orders", (df["status"] == "On-Time").sum())
col3.metric("Critical Delays", (df["status"] == "Critical Delay").sum())

# =========================
# Alerts
# =========================
critical = df[df["status"] == "Critical Delay"]

if not critical.empty:
    st.error(f"🚨 {len(critical)} Critical Delays detected!")

# =========================
# Data Table
# =========================
st.subheader("📋 Simulation Data")
st.dataframe(df)

# =========================
# Charts
# =========================
st.subheader("📦 Status Distribution")
st.bar_chart(df["status"].value_counts())

st.subheader("📈 Orders by Warehouse")
st.bar_chart(df["warehouse"].value_counts())

# =========================
# Delay Analysis
# =========================
st.subheader("⏱️ Average Delay by Status")
st.dataframe(df.groupby("status")["delay_days"].mean())

# =========================
# Filter
# =========================
st.subheader("🔍 Filter by Warehouse")

warehouse = st.selectbox("Select Warehouse", df["warehouse"].unique())

filtered_df = df[df["warehouse"] == warehouse]
st.dataframe(filtered_df)

st.success("✅ Dashboard Loaded Successfully!")
