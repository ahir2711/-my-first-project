import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

CATEGORICAL = ["category", "area"]
NUMERIC = ["month", "days_pending"]

def add_features(df):
    df = df.copy()
    df["is_monsoon"] = df["month"].isin([6,7,8,9]).astype(int)
    df["is_weekend"] = 0
    df["pending_bucket"] = pd.cut(df["days_pending"], bins=[-1,3,7,100], labels=["Low","Medium","High"])
    return df

def get_preprocessor():
    return ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
        ("num", StandardScaler(), NUMERIC + ["is_monsoon"])
    ])

if __name__ == "__main__":
    df = pd.read_csv("complaints_clean.csv")
    df = add_features(df)
    print(df.head())
    print(df.columns.tolist())
    df.to_csv("complaints_features.csv", index=False)
    print("Saved complaints_features.csv", df.shape)