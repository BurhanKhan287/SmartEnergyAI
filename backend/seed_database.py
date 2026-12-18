
from pathlib import Path
import pandas as pd

from backend.app.database.connection import SessionLocal
from backend.app.models.database_models import ConsumptionHistory


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "hourly_energy_features.csv"


def import_consumption_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["datetime"])

    db = SessionLocal()

    updated_records = 0
    new_records = 0

    try:
        existing_records = {
            record.timestamp: record
            for record in db.query(ConsumptionHistory).all()
        }

        for _, row in df.iterrows():
            timestamp = row["datetime"].to_pydatetime()

            if timestamp in existing_records:
                record = existing_records[timestamp]

                record.usage_kw = float(row["Usage (kW)"])
                record.br_3_ac_kw = float(row["BR_3_AC (kW)"])
                record.br_1_ac_kw = float(row["BR_1_AC (kW)"])
                record.br_2_ac_kw = float(row["BR_2_AC (kW)"])
                record.kitchen_kw = float(row["Kitchen (kW)"])

                updated_records += 1

            else:
                record = ConsumptionHistory(
                    timestamp=timestamp,
                    usage_kw=float(row["Usage (kW)"]),
                    br_3_ac_kw=float(row["BR_3_AC (kW)"]),
                    br_1_ac_kw=float(row["BR_1_AC (kW)"]),
                    br_2_ac_kw=float(row["BR_2_AC (kW)"]),
                    kitchen_kw=float(row["Kitchen (kW)"])
                )

                db.add(record)
                new_records += 1

        db.commit()

        total_records = db.query(ConsumptionHistory).count()

        print(f"Updated records: {updated_records}")
        print(f"New records imported: {new_records}")
        print(f"Total records in database: {total_records}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    import_consumption_data()
