import pandas as pd
import json
from pathlib import Path

EXPECTED_SCHEMA = {
    "category": "object",
    "area": "object",
    "month": "numeric",
    "days_pending": "numeric",
    "priority": "object",
}

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def check_schema(df: pd.DataFrame) -> dict:
    report = {}
    for col, dtype in EXPECTED_SCHEMA.items():
        if col not in df.columns:
            report[col] = "MISSING COLUMN"
        elif dtype == "numeric" and not pd.api.types.is_numeric_dtype(df[col]):
            report[col] = f"WRONG TYPE: {df[col].dtype}"
        else:
            report[col] = "OK"
    extra = [c for c in df.columns if c not in EXPECTED_SCHEMA]
    report["extra_columns"] = extra
    return report

def quality_report(df: pd.DataFrame) -> dict:
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicates": int(df.duplicated().sum()),
        "missing_total": int(df.isna().sum().sum()),
        "missing_by_column": df.isna().sum().to_dict(),
        "missing_percent": (df.isna().mean() * 100).round(2).to_dict(),
        "schema_check": check_schema(df),
    }

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df = df.drop_duplicates()
    
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].astype(str).str.strip().str.lower()
            df[col] = df[col].replace("nan", "unknown").fillna("unknown")
    return df

def run_pipeline(input_path="data/raw/data.csv", 
                 output_path="data/processed/clean_data.csv"):
    df_raw = load_data(input_path)
    
    report_before = quality_report(df_raw)
    print("BEFORE:", json.dumps(report_before, indent=2, default=str))
    
    df_clean = clean_data(df_raw)
    
    report_after = quality_report(df_clean)
    print("AFTER:", json.dumps(report_after, indent=2, default=str))
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path("reports").mkdir(exist_ok=True)
    df_clean.to_csv(output_path, index=False)
    
    with open("reports/data_quality_report.json", "w") as f:
        json.dump({"before": report_before, "after": report_after}, f, indent=2, default=str)
    
    print(f"Saved clean data to {output_path}")
    return df_clean

if __name__ == "__main__":
    run_pipeline("complaints.csv", "complaints_clean.csv")