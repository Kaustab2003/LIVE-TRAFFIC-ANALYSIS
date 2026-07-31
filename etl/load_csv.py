"""Incrementally load appended CSV rows into PostgreSQL staging."""
import csv
from pathlib import Path
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SQL_DIR = PROJECT_ROOT / "sql"
CSV_PATH = PROJECT_ROOT / "raw_data" / "traffic_data.csv"

def execute_sql_file(connection, filename: str) -> None:
    connection.execute(text((SQL_DIR / filename).read_text(encoding="utf-8")))

def load_new_rows(database_url: str, csv_path: Path = CSV_PATH) -> int:
    if not csv_path.exists() or csv_path.stat().st_size == 0: return 0
    engine = create_engine(database_url)
    source_file = str(csv_path.resolve())
    with engine.begin() as connection:
        execute_sql_file(connection, "01_staging.sql")
        checkpoint = connection.execute(text("SELECT last_row_number FROM staging.etl_file_checkpoint WHERE source_file=:file"), {"file": source_file}).scalar() or 0
        with csv_path.open(newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        new_rows = rows[checkpoint:]
        if not new_rows: return 0
        for number, row in enumerate(new_rows, start=checkpoint + 1):
            row["source_file"], row["source_row_number"] = source_file, number
        columns = list(new_rows[0])
        statement = text(f"INSERT INTO staging.stg_trip_events ({','.join(columns)}) VALUES ({','.join(':'+c for c in columns)}) ON CONFLICT (source_file,source_row_number) DO NOTHING")
        connection.execute(statement, new_rows)
        connection.execute(text("INSERT INTO staging.etl_file_checkpoint(source_file,last_row_number) VALUES(:file,:row) ON CONFLICT(source_file) DO UPDATE SET last_row_number=EXCLUDED.last_row_number,updated_at=now()"), {"file": source_file, "row": checkpoint + len(new_rows)})
        return len(new_rows)
