"""Shared settings for the traffic analytics generator."""
from pathlib import Path
import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "raw_data" / "traffic_data.csv"
DEFAULT_BATCH_SIZE = 100
DEFAULT_INTERVAL_SECONDS = 10
HISTORICAL_DAYS = 90
CSV_COLUMNS = [
    "trip_id", "event_timestamp", "driver_id", "passenger_id", "vehicle_id", "pickup_latitude", "pickup_longitude", "drop_latitude", "drop_longitude", "city", "state", "country", "distance_km", "duration_min", "speed_kmph", "fuel_consumed_l", "traffic_level", "weather", "fare", "payment_method", "driver_rating", "passenger_rating", "ride_status", "vehicle_type", "peak_hour", "accident_reported",
]
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    DATABASE_URL = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "postgres"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.getenv("POSTGRES_DB", "traffic_analytics"),
    )
