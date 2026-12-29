# Complaint Priority Prediction

L7 Capstone project to predict complaint priority and visualize complaint data.

## Features
- Dashboard with total complaints, categories, areas, high priority count
- Category and area charts
- Priority prediction with probability
- Model performance and limitations

## Run Locally
pip install -r requirements.txt
streamlit run app.py

## Files
- app.py - Streamlit dashboard
- model.pkl - Trained model
- metrics.json - Model metrics
- test_app.py - Smoke tests
- final_screenshot.png - App screenshot

## Tests
python -m pytest test_app.py -v
Result: 2 passed

## Limitations
Small dataset, perfect score may not generalize to new data.