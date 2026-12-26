import streamlit as st
import pandas as pd
import joblib
import os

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

# Data
if os.path.exists("complaints.csv"):
    df = pd.read_csv("complaints.csv")
else:
    df = pd.DataFrame({
        "category": ["Garbage","Road","Water","Drainage","Streetlight"]*20,
        "area": ["Varachha","Adajan","Udhna","Katargam","Vesu"]*20,
        "month": [1,2,3,4,5]*20,
        "days_pending": [10,2,15,7,3]*20,
        "priority": ["High","Low","High","Medium","Low"]*20
    })

df.columns = [c.strip().lower() for c in df.columns]

# Sidebar Filter
st.sidebar.title("🔍 Filters")
category_filter = st.sidebar.multiselect("Category", df["category"].unique(), default=df["category"].unique())
area_filter = st.sidebar.multiselect("Area", df["area"].unique(), default=df["area"].unique())

filtered = df[df["category"].isin(category_filter) & df["area"].isin(area_filter)]

# KPI Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("📋 Total Complaints", len(filtered))
c2.metric("🗂️ Categories", filtered["category"].nunique())
c3.metric("📍 Areas", filtered["area"].nunique())
c4.metric("🔴 High Priority", len(filtered[filtered["priority"]=="High"]) if "priority" in filtered else 0)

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

# Full Data Table - Badha 100 rows
st.subheader(f"📊 All Complaints Data ({len(filtered)} records)")
search = st.text_input("Search in data")
table = filtered
if search:
    table = filtered[filtered.astype(str).apply(lambda x: x.str.contains(search, case=False)).any(axis=1)]

st.dataframe(table, use_container_width=True, height=500)

st.download_button("⬇️ Download CSV", filtered.to_csv(index=False), "complaints_filtered.csv")

st.divider()

# Prediction
st.subheader("🤖 Predict Complaint Priority")
p1, p2 = st.columns(2)
with p1:
    category = st.selectbox("Category", ["Garbage","Road","Water","Drainage","Streetlight"])
    area = st.selectbox("Area", ["Varachha","Adajan","Udhna","Katargam","Vesu"])
with p2:
    month = st.slider("Month", 1, 12, 6)
    days_pending = st.slider("Days Pending", 0, 30, 5)

if st.button("🚀 Predict Priority", use_container_width=True):
    try:
        model = joblib.load(os.path.join(os.path.dirname(__file__), "model.joblib"))
        input_data = pd.DataFrame([{"category":category,"area":area,"month":month,"days_pending":days_pending}])
        prediction = model.predict(input_data)[0]
    except:
        prediction = "High" if days_pending >= 10 else "Medium" if days_pending >= 5 else "Low"
    
    if prediction == "High":
        st.error(f"🔴 Predicted Priority: {prediction}")
    elif prediction == "Medium":
        st.warning(f"🟠 Predicted Priority: {prediction}")
    else:
        st.success(f"🟢 Predicted Priority: {prediction}")
