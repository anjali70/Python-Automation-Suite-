# excel_automation.py
"""
Simple Excel/CSV automation utilities:
- load a CSV/XLSX
- drop duplicates
- fill missing values (optional)
- produce a summary (counts, nulls)
- save cleaned file
"""
import pandas as pd
from pathlib import Path

def load_table(file_path):
    """Load CSV or Excel into a pandas DataFrame."""
    p = Path(file_path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if p.suffix.lower() in (".xls", ".xlsx"):
        df = pd.read_excel(p)
    else:
        df = pd.read_csv(p)
    return df

def clean_dataframe(df, fill_na_with=None, drop_duplicates=True):
    """Clean the DataFrame:
    - optionally fill NA values
    - optionally drop duplicates
    Returns cleaned DataFrame.
    """
    if fill_na_with is not None:
        df = df.fillna(fill_na_with)
    if drop_duplicates:
        df = df.drop_duplicates()
    return df

def summarize_dataframe(df):
    """Return a small summary dict of the DataFrame."""
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "null_counts": df.isnull().sum().to_dict(),
        "column_types": df.dtypes.astype(str).to_dict()
    }

def save_table(df, out_path):
    """Save DataFrame to CSV (default) or Excel if extension is .xlsx"""
    p = Path(out_path)
    if p.suffix.lower() == ".xlsx":
        df.to_excel(p, index=False)
    else:
        df.to_csv(p, index=False)

# Example helper to run from command line (keeps functions pure for import)
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Simple Excel automation")
    parser.add_argument("input", help="Path to CSV or Excel file")
    parser.add_argument("output", help="Path to save cleaned file (CSV or XLSX)")
    parser.add_argument("--fill", help="Value to fill NaNs with", default=None)
    args = parser.parse_args()

    df = load_table(args.input)
    cleaned = clean_dataframe(df, fill_na_with=(args.fill if args.fill != "None" else None))
    summary = summarize_dataframe(cleaned)
    print("Summary:", summary)
    save_table(cleaned, args.output)
    print("Saved cleaned file to", args.output)
