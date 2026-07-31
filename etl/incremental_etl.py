"""Run the complete idempotent CSV-to-warehouse ETL cycle."""
import sys
from pathlib import Path
from sqlalchemy import create_engine

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "data_generator"))
sys.path.insert(0, str(Path(__file__).parent))
from config import DATABASE_URL
from load_csv import SQL_DIR, load_new_rows

def main() -> None:
    rows = load_new_rows(DATABASE_URL)
    engine = create_engine(DATABASE_URL)
    with engine.begin() as connection:
        for filename in ["02_cleaning.sql", "03_dimensions.sql", "04_fact.sql", "05_views.sql"]:
            connection.exec_driver_sql((SQL_DIR / filename).read_text(encoding="utf-8"))
    print(f"ETL completed. Loaded {rows} new staging rows and refreshed warehouse.")

if __name__ == "__main__": main()
