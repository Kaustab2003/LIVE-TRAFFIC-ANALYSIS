"""Append simulated ride events to raw_data/traffic_data.csv."""
import argparse, csv, time
from config import CSV_COLUMNS, DEFAULT_BATCH_SIZE, DEFAULT_INTERVAL_SECONDS, RAW_DATA_PATH
from fake_data import create_trip_event

def write_batch(batch_size: int) -> int:
    RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    header = not RAW_DATA_PATH.exists() or RAW_DATA_PATH.stat().st_size == 0
    with RAW_DATA_PATH.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
        if header: writer.writeheader()
        writer.writerows(create_trip_event() for _ in range(batch_size))
    return batch_size

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate synthetic ride events.")
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument("--continuous", action="store_true")
    parser.add_argument("--interval", type=int, default=DEFAULT_INTERVAL_SECONDS)
    args = parser.parse_args()
    while True:
        print(f"Appended {write_batch(args.batch_size)} events to {RAW_DATA_PATH}")
        if not args.continuous: break
        time.sleep(args.interval)
