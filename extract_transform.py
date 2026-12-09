
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "equipment_data.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "equipment_cleaned.csv"


def extract_data():
    """Read raw equipment data."""
    print("Starting data extraction...")

    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {RAW_FILE}")

    df = pd.read_csv(RAW_FILE)

    print(f"Extracted {len(df)} records.")
    return df


def transform_data(df):
    """Clean and validate equipment records."""
    print("Starting data transformation...")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # Clean text columns
    text_columns = df.select_dtypes(include="object").columns
    for column in text_columns:
        df[column] = df[column].str.strip()

    # Convert date columns
    date_columns = [
        "installation_date",
        "last_maintenance_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

    # Convert numeric columns
    numeric_columns = [
        "operating_hours",
        "failure_count",
        "energy_consumption_kwh"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Validate required fields
    required_columns = [
        "equipment_id",
        "equipment_name",
        "equipment_type",
        "location",
        "status"
    ]

    df = df.dropna(subset=required_columns)

    # Remove invalid numerical values
    df = df[
        (df["operating_hours"] >= 0) &
        (df["failure_count"] >= 0) &
        (df["energy_consumption_kwh"] >= 0)
    ]

    print(f"Records after cleaning: {len(df)}")
    return df


def load_data(df):
    """Save transformed data."""
    print("Saving cleaned dataset...")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Cleaned data saved to: {OUTPUT_FILE}")


def main():
    df = extract_data()
    cleaned_df = transform_data(df)
    load_data(cleaned_df)

    print("\nETL pipeline completed successfully!")
    print(cleaned_df.head())


if __name__ == "__main__":
    main()
