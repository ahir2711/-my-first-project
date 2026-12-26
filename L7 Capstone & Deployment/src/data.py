import pandas as pd
import os

EXPECTED_COLUMNS = ["category", "area", "month", "days_pending", "priority"]
VALID_PRIORITY = ["Low", "Medium", "High"]

def load_data(path="complaints.csv"):
    """Repeatable data loading"""
    if not os.path.exists(path):
        raise FileNotFoundError(f"{path} file mali nahi")
    df = pd.read_csv(path)
    print(f"Loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def check_schema(df):
    """Schema checks"""
    df.columns = [c.strip().lower() for c in df.columns]
    missing_cols = [c for c in EXPECTED_COLUMNS if c not in df.columns]
    extra_cols = [c for c in df.columns if c not in EXPECTED_COLUMNS]
    
    print("Columns:", df.columns.tolist())
    print("Missing columns:", missing_cols if missing_cols else "None")
    print("Extra columns:", extra_cols if extra_cols else "None")
    print("Data types:\n", df.dtypes)
    return missing_cols

def check_missingness(df):
    """Missing values record karo"""
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    report = pd.DataFrame({"missing_count": missing, "missing_%": missing_pct})
    print(report)
    return report

def check_duplicates(df):
    """Duplicates record karo"""
    dup = df.duplicated().sum()
    print(f"Duplicate rows: {dup} ({dup/len(df)*100:.2f}%)")
    return dup

def clean_data(df):
    """Repeatable cleaning pipeline"""
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    
    # Text clean
    for col in ["category", "area", "priority"]:
        if col in df:
            df[col] = df[col].astype(str).str.strip().str.title()
    
    # Priority fix
    df = df[df["priority"].isin(VALID_PRIORITY)]
    
    # Numeric fix
    df["month"] = pd.to_numeric(df["month"], errors="coerce")
    df["days_pending"] = pd.to_numeric(df["days_pending"], errors="coerce")
    
    # Range check
    df = df[(df["month"].between(1, 12)) & (df["days_pending"] >= 0)]
    
    # Missing ane duplicates kadho
    df = df.dropna().drop_duplicates().reset_index(drop=True)
    
    print(f"Cleaned: {df.shape[0]} rows bachi")
    return df

def run_pipeline(input_path="complaints.csv", output_path="complaints_clean.csv"):
    df = load_data(input_path)
    print("\n--- SCHEMA CHECK ---")
    check_schema(df)
    print("\n--- MISSINGNESS ---")
    check_missingness(df)
    print("\n--- DUPLICATES ---")
    check_duplicates(df)
    
    clean_df = clean_data(df)
    clean_df.to_csv(output_path, index=False)
    print(f"\nSaved: {output_path}")
    return clean_df

if __name__ == "__main__":
    run_pipeline()