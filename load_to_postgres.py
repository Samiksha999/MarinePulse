
import pandas as pd
import getpass
import logging

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input dataset
CSV_FILE = BASE_DIR / "data" / "processed" / "equipment_cleaned.csv"

# Create logs directory
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Configure logging
LOG_FILE = LOG_DIR / "marinepulse.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

# PostgreSQL connection
password = getpass.getpass("Enter PostgreSQL password: ")

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=password,
    host="127.0.0.1",
    port=5433,
    database="marinepulse"
)


def load_data():

    engine = None

    try:
        logger.info("ETL loading process started.")

        print("Reading cleaned equipment data...")

        if not CSV_FILE.exists():
            raise FileNotFoundError(f"Dataset not found: {CSV_FILE}")

        df = pd.read_csv(CSV_FILE)

        if df.empty:
            raise ValueError("Input dataset is empty.")

        # Convert missing values to None for PostgreSQL
        df = df.astype(object).where(pd.notna(df), None)

        records = df.to_dict(orient="records")

        logger.info("Dataset loaded. Records found: %s", len(records))

        engine = create_engine(DATABASE_URL)

        print("Connecting to PostgreSQL...")
        logger.info("Connecting to PostgreSQL.")

        upsert_query = text("""
            INSERT INTO equipment (
                equipment_id,
                equipment_name,
                equipment_type,
                location,
                installation_date,
                last_maintenance_date,
                operating_hours,
                failure_count,
                energy_consumption_kwh,
                status
            )
            VALUES (
                :equipment_id,
                :equipment_name,
                :equipment_type,
                :location,
                :installation_date,
                :last_maintenance_date,
                :operating_hours,
                :failure_count,
                :energy_consumption_kwh,
                :status
            )
            ON CONFLICT (equipment_id)
            DO UPDATE SET
                equipment_name = EXCLUDED.equipment_name,
                equipment_type = EXCLUDED.equipment_type,
                location = EXCLUDED.location,
                installation_date = EXCLUDED.installation_date,
                last_maintenance_date = EXCLUDED.last_maintenance_date,
                operating_hours = EXCLUDED.operating_hours,
                failure_count = EXCLUDED.failure_count,
                energy_consumption_kwh = EXCLUDED.energy_consumption_kwh,
                status = EXCLUDED.status
        """)

        with engine.begin() as connection:
            connection.execute(upsert_query, records)

        with engine.connect() as connection:
            count = connection.execute(
                text("SELECT COUNT(*) FROM equipment")
            ).scalar()

        print(f"Records processed: {len(records)}")
        print("Incremental loading completed successfully!")
        print(f"Total records in PostgreSQL: {count}")

        logger.info("Records processed: %s", len(records))
        logger.info("Total records in PostgreSQL: %s", count)
        logger.info("ETL loading process completed successfully.")

    except Exception:
        logger.exception("ETL loading process failed.")
        print("ETL loading failed. Check logs/marinepulse.log for details.")
        raise

    finally:
        if engine is not None:
            engine.dispose()


if __name__ == "__main__":
    load_data()
