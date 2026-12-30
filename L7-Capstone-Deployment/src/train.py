import pandas as pd
import joblib
import sys
sys.path.append("src")

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, f1_score, classification_report

from features import add_features, get_preprocessor

def train():
    df = pd.read_csv("complaints_clean.csv")
    df = add_features(df)

    X = df[["category", "area", "month", "days_pending", "is_monsoon"]]
    y = df["priority"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    models = {
        "LogisticRegression": LogisticRegression(max_iter=1000),
        "RandomForest": RandomForestClassifier(random_state=42)
    }

    best_model = None
    best_f1 = 0
    best_name = ""

    for name, model in models.items():
        pipe = Pipeline([
            ("preprocessor", get_preprocessor()),
            ("model", model)
        ])
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)
        
        acc = accuracy_score(y_test, pred)
        f1 = f1_score(y_test, pred, average="weighted")
        print(f"{name}: Accuracy={acc:.3f}, F1={f1:.3f}")
        
        if f1 > best_f1:
            best_f1, best_model, best_name = f1, pipe, name

    print(f"\nBest Model: {best_name} | F1={best_f1:.3f}")
    print(classification_report(y_test, best_model.predict(X_test)))

    joblib.dump(best_model, "model.joblib")
    print("Saved model.joblib")
    return best_model

if __name__ == "__main__":
    train()