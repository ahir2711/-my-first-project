import pandas as pd
import pickle
import json
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix

df = pd.read_csv("complaints_clean.csv")
X = df[["category", "area", "month", "days_pending"]]
y = df["priority"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

preprocess = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["category", "area"]),
    ("num", StandardScaler(), ["month", "days_pending"]),
])

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Baseline
baseline = Pipeline([("preprocess", preprocess),
                     ("clf", DummyClassifier(strategy="most_frequent"))])

# Candidate 1
candidate1 = Pipeline([("preprocess", preprocess),
                       ("clf", LogisticRegression(max_iter=1000, class_weight="balanced"))])

# Candidate 2
candidate2 = Pipeline([("preprocess", preprocess),
                       ("clf", RandomForestClassifier(random_state=42, class_weight="balanced"))])

models = {"baseline_dummy": baseline, "logistic_regression": candidate1, "random_forest": candidate2}
cv_results = {}

for name, model in models.items():
    scores = cross_val_score(model, X_train, y_train, cv=cv, scoring="f1_macro")
    cv_results[name] = round(scores.mean(), 4)
    print(name, "CV F1 Macro:", cv_results[name])

# Tune best candidate: RandomForest
param_grid = {
    "clf__n_estimators": [100, 200],
    "clf__max_depth": [None, 5, 10],
    "clf__min_samples_leaf": [1, 2]
}
grid = GridSearchCV(candidate2, param_grid, cv=cv, scoring="f1_macro")
grid.fit(X_train, y_train)
best_model = grid.best_estimator_
print("Best Params:", grid.best_params_)
print("Best CV F1:", grid.best_score_)

# Evaluate test only once
y_pred = best_model.predict(X_test)
metrics = {
    "cv_f1_macro": cv_results,
    "best_model": "random_forest",
    "best_params": {k: str(v) for k, v in grid.best_params_.items()},
    "best_cv_f1_macro": round(grid.best_score_, 4),
    "test_accuracy": round(accuracy_score(y_test, y_pred), 4),
    "test_f1_macro": round(f1_score(y_test, y_pred, average="macro"), 4),
    "confusion_matrix": confusion_matrix(y_test, y_pred).tolist(),
    "classification_report": classification_report(y_test, y_pred, output_dict=True),
    "limitations": [
        "Dataset is small with only 487 rows",
        "Priority is imbalanced with 67% high priority",
        "100% accuracy suggests priority follows a rule based on days_pending, real data may give lower accuracy",
        "Only 4 features are used, no complaint text, location coordinates, or department workload",
        "Model is trained on one city area data, may not generalize to other cities"
    ]
}

print("Test Accuracy:", metrics["test_accuracy"])
print(classification_report(y_test, y_pred))

with open("metrics.json", "w") as f:
    json.dump(metrics, f, indent=2)

with open("model.pkl", "wb") as f:
    pickle.dump(best_model, f)

print("Saved metrics.json and model.pkl")