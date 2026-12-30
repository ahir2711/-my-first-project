import streamlit as st
import pandas as pd
import pickle
import json
import os
from pathlib import Path
BASE_DIR = Path(__file__).parent

st.set_page_config(page_title="Civic Complaint Analytics", layout="wide", page_icon="🏙️")

st.markdown("""
<style>
.stApp {background-color: #0f172a;}
h1, h2, h3 {color: white;}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    padding: 20px; border-radius: 15px; color: white;
}
[data-testid="stMetricLabel"], [data-testid="stMetricValue"] {color: white !important;}
</style>
""", unsafe_allow_html=True)

st.title("🏙️ Public Complaint & Civic Issue Analytics")
st.caption("L7 Capstone & Deployment Project | Smart City Dashboard")

# Data - Clean file only, 487 rows
df = pd.read_csv(BASE_DIR / "complaints_clean.csv")
df.columns = [c.strip().lower() for c in df.columns]
for col in ["category", "area", "priority"]:
    df[col] = df[col].astype(str).str.strip().str.lower()

# Sidebar Filter
st.sidebar.title("🔍 Filters")
category_filter = st.sidebar.multiselect("Category", sorted(df["category"].unique()), default=sorted(df["category"].unique()))
area_filter = st.sidebar.multiselect("Area", sorted(df["area"].unique()), default=sorted(df["area"].unique()))

filtered = df[df["category"].isin(category_filter) & df["area"].isin(area_filter)]

# KPI Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("📋 Total Complaints", len(filtered))
c2.metric("🗂️ Categories", filtered["category"].nunique())
c3.metric("📍 Areas", filtered["area"].nunique())
c4.metric("🔴 High Priority", (filtered["priority"] == "high").sum())

st.divider()

# Charts
col1, col2 = st.columns(2)
with col1:
    st.subheader("🗂️ Complaints by Category")
    st.bar_chart(filtered["category"].value_counts(), color="#7c3aed")
with col2:
    st.subheader("📍 Complaints by Area")
    st.bar_chart(filtered["area"].value_counts(), color="#2563eb")

col3, col4 = st.columns(2)
with col3:
    st.subheader("🚨 Priority Distribution")
    st.bar_chart(filtered["priority"].value_counts(), color="#ef4444")
with col4:
    st.subheader("📅 Complaints by Month")
    st.line_chart(filtered.groupby("month").size(), color="#22c55e")

# Data Table
st.subheader(f"📊 All Complaints Data ({len(filtered)} records)")
search = st.text_input("Search in data")
table = filtered
if search:
    table = filtered[filtered.astype(str).apply(lambda x: x.str.contains(search, case=False)).any(axis=1)]
st.dataframe(table, use_container_width=True, height=500)
st.download_button("⬇️ Download CSV", filtered.to_csv(index=False), "complaints_filtered.csv")

st.divider()

# Prediction
st.header("🔮 Predict Complaint Priority")
with open(BASE_DIR / "model.pkl", "rb") as f:
    model = pickle.load(f)

p1, p2 = st.columns(2)
with p1:
    category = st.selectbox("Category", sorted(df["category"].unique()))
    area = st.selectbox("Area", sorted(df["area"].unique()))
with p2:
    month = st.slider("Month", 1, 12, 6)
    days_pending = st.slider("Days Pending", 0, 30, 10)

if st.button("Predict Priority"):
    data = pd.DataFrame([{
        "category": category,
        "area": area,
        "month": month,
        "days_pending": days_pending
    }])
    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0]
    classes = model.classes_

    st.success(f"Predicted Priority: {prediction.upper()}")
    st.write("Prediction Probability:")
    prob_df = pd.DataFrame({"Priority": classes, "Probability": probability})
    st.bar_chart(prob_df.set_index("Priority"))
    st.dataframe(prob_df)

st.divider()
st.header("Model Performance")

try:
    with open(BASE_DIR / "metrics.json") as f:
        metrics = json.load(f)

    col1, col2, col3 = st.columns(3)
    col1.metric("Best Model", metrics["best_model"])
    col2.metric("Test Accuracy", metrics["test_accuracy"])
    col3.metric("Test F1 Macro", metrics["test_f1_macro"])

    st.subheader("Cross Validation F1 Macro")
    st.bar_chart(metrics["cv_f1_macro"])

    st.subheader("Best Parameters")
    st.json(metrics["best_params"])

    st.subheader("Limitations")
    for item in metrics["limitations"]:
        st.write("- " + item)

except FileNotFoundError:
    st.warning("metrics.json not found. Run python train.py first.")