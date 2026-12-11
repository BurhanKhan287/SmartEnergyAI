
from pathlib import Path
import pandas as pd

from backend.app.database.connection import SessionLocal
from backend.app.models.database_models import ConsumptionHistory


# Locate the processed dataset
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "hourly_energy_features.csv"


def import_consumption_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["datetime"])

    records = [
        ConsumptionHistory(
            timestamp=row["datetime"].to_pydatetime(),
            usage_kw=float(row["Usage (kW)"])
        )
        for _, row in df.iterrows()
    ]

    db = SessionLocal()

    try:
        existing_timestamps = {
            timestamp
            for (timestamp,) in db.query(
                ConsumptionHistory.timestamp
            ).all()
        }

        new_records = [
            record for record in records
            if record.timestamp not in existing_timestamps
        ]

        db.add_all(new_records)
        db.commit()

        total_records = db.query(ConsumptionHistory).count()

        print(f"New records imported: {len(new_records)}")
        print(f"Total records in database: {total_records}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    import_consumption_data()
