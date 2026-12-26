# Public Complaint & Civic Issue Analytics

A machine learning project to analyze public civic complaints, predict complaint priority, and visualize complaint patterns through a dashboard.

## Problem
Cities receive many complaints related to garbage, road, water, drainage, and streetlight. Manual handling is slow, so priority prediction helps authorities resolve urgent complaints first.

## Dataset
See `dataset_source.md` for dataset details and license.

## Features Used
- Month
- Weekday
- Weekend
- Is_Monsoon
- Resolution_Days
- Priority_Num

## Project Files
| File | Work |
|---|---|
| features.ipynb | Feature engineering |
| imbalance.ipynb | Class imbalance handling |
| diagnostics.ipynb | Model diagnostics |
| clustering.ipynb | K-Means clustering |
| pca.ipynb | PCA analysis |
| train_compare.py | Compare ML models |
| train_model.py | Train final model |
| test_model.py | Test saved model |
| model.joblib | Saved ML pipeline |
| capstone_plan.md | L7 capstone plan |

## Results
- Best Model: Logistic Regression
- Accuracy: 0.720
- F1 Score: 0.603
- PCA: PC1 52.95% + PC2 42.46% = 95.42% variance explained

## How to Run
```bash
pip install pandas scikit-learn joblib matplotlib streamlit plotly
python train_model.py
python test_model.py
streamlit run app.py

## Data Pipeline
- `src/data.py` - Repeatable loading & cleaning pipeline
- `clean.ipynb` - Missingness, duplicates & schema checks
- Output: `complaints_clean.csv`