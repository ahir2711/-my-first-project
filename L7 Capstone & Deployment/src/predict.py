import pandas as pd
import joblib
import sys
sys.path.append("src")
from features import add_features

def predict_one(category, area, month, days_pending):
    model = joblib.load("model.joblib")
    data = pd.DataFrame([{
        "category": category,
        "area": area,
        "month": month,
        "days_pending": days_pending
    }])
    data = add_features(data)
    data = data[["category", "area", "month", "days_pending", "is_monsoon"]]
    return model.predict(data)[0]

if __name__ == "__main__":
    result = predict_one("Garbage", "Varachha", 6, 15)
    print("Predicted Priority:", result)