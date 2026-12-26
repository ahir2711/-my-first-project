# L7 Capstone Plan
## Public Complaint & Civic Issue Analytics

## 1. Dataset Source
- **Dataset:** NYC 311 Service Requests
- **Source:** https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2010-to-Present/erm2-nwe9
- **License:** Open Data License - free to use for education and research
- **Why selected:** It contains real public complaints like garbage, road, water, drainage and streetlight, similar to Surat civic issues.

## 2. Objective
To analyze public civic complaints, identify top complaint categories and areas, predict complaint priority and resolution status, and help authorities take faster decisions through an interactive dashboard.

## 3. Data Dictionary

| Column | Type | Description |
|---|---|---|
| Date | Date | Complaint submission date |
| Category | Text | Garbage, Road, Water, Drainage, Streetlight |
| Area | Text | Varachha, Adajan, Udhna, Katargam, Vesu |
| Priority | Text | Low, Medium, High |
| Status | Text | Pending, Resolved |
| Resolution_Days | Number | Days taken to resolve complaint |
| Month | Number | Month extracted from Date |
| Weekday | Number | Day of week, 0=Monday |
| Weekend | Number | 1 if Saturday/Sunday else 0 |
| Is_Monsoon | Number | 1 if June-September else 0 |
| Priority_Num | Number | Low=0, Medium=1, High=2 |

## 4. Success Metric
- **Primary Metric:** F1 Score (weighted) >= 0.60
- **Secondary Metric:** Accuracy >= 0.70
- **Current Result:** Logistic Regression Accuracy = 0.720, F1 = 0.603
- **PCA Result:** PC1 + PC2 = 95.42% variance explained

## 5. Scope

### In Scope
- Login and Register for Admin and User
- Add new complaint with category, area and photo
- Admin dashboard with charts and heatmap
- Priority and status prediction using ML model
- Report download in CSV format

### Out of Scope
- Real payment system
- Live GPS tracking
- Mobile app for Android/iOS
- Direct connection with Surat Municipal Corporation server

## 6. Tasks

| Task | File | Status |
|---|---|---|
| Data cleaning and EDA | features.ipynb | Done |
| Handle class imbalance | imbalance.ipynb | Done |
| Model diagnostics | diagnostics.ipynb | Done |
| Clustering analysis | clustering.ipynb | Done |
| PCA analysis | pca.ipynb | Done |
| Train and compare models | train_compare.py | Done |
| Save best pipeline | model.joblib | Done |
| Test saved model | test_model.py | Done |
| Streamlit dashboard deployment | app.py | Pending |

## 7. Deployment Plan
- **Framework:** Streamlit
- **Model File:** model.joblib
- **Libraries:** pandas, scikit-learn, plotly, joblib, streamlit
- **Run Command:** streamlit run app.py