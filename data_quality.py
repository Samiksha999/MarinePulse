
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "equipment_cleaned.csv"


def run_quality_checks():

    print("\nMARINEPULSE DATA QUALITY REPORT")
    print("=" * 40)

    df = pd.read_csv(DATA_FILE)

    checks = {
        "Total records": len(df),
        "Missing values": int(df.isnull().sum().sum()),
        "Duplicate equipment IDs": int(
            df["equipment_id"].duplicated().sum()
        ),
        "Negative operating hours": int(
            (df["operating_hours"] < 0).sum()
        ),
        "Negative energy consumption": int(
            (df["energy_consumption_kwh"] < 0).sum()
        ),
        "Invalid statuses": int(
            (~df["status"].isin(["Operational", "Maintenance"])).sum()
        )
    }

    for check, result in checks.items():
        print(f"{check}: {result}")

    passed = all(value == 0 for key, value in checks.items()
                 if key != "Total records")

    print("=" * 40)

    if passed:
        print("RESULT: ALL QUALITY CHECKS PASSED")
    else:
        print("RESULT: QUALITY ISSUES DETECTED")

    return passed


if __name__ == "__main__":
    run_quality_checks()
