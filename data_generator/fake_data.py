"""Create realistic, fully synthetic ride events."""
from datetime import datetime, timedelta
import random
import uuid
from typing import Optional
from city_routes import CITIES
from weather import WEATHER_CONDITIONS
from config import HISTORICAL_DAYS


def random_event_timestamp() -> datetime:
    """Return a timestamp spread over the recent period for dashboard analysis."""
    now = datetime.now().replace(microsecond=0)
    seconds_back = random.randint(0, HISTORICAL_DAYS * 24 * 60 * 60 - 1)
    return now - timedelta(seconds=seconds_back)

def create_trip_event(event_time: Optional[datetime] = None) -> dict:
    event_time = event_time or random_event_timestamp()
    city, city_data = random.choice(list(CITIES.items()))
    lat, lon = city_data["centre"]
    pickup_lat, pickup_lon = lat + random.uniform(-.12, .12), lon + random.uniform(-.12, .12)
    drop_lat, drop_lon = pickup_lat + random.uniform(-.10, .10), pickup_lon + random.uniform(-.10, .10)
    weather = random.choice(WEATHER_CONDITIONS)
    traffic = random.choices(["Low", "Medium", "High"], [25, 45, 30])[0]
    distance = round(random.uniform(1, 35), 2)
    speed = round(max(8, random.gauss({"Low": 42, "Medium": 28, "High": 16}[traffic] * (.8 if weather in {"Rain", "Storm", "Fog"} else 1), 5)), 2)
    duration, status = max(4, round(distance / speed * 60)), random.choices(["Completed", "Cancelled", "In Progress"], [88, 8, 4])[0]
    return {"trip_id": f"TRIP-{uuid.uuid4().hex[:12].upper()}", "event_timestamp": event_time.isoformat(sep=" "), "driver_id": f"DRV-{random.randint(1,500):04d}", "passenger_id": f"PSG-{random.randint(1,5000):05d}", "vehicle_id": f"VEH-{random.randint(1,750):04d}", "pickup_latitude": round(pickup_lat,6), "pickup_longitude": round(pickup_lon,6), "drop_latitude": round(drop_lat,6), "drop_longitude": round(drop_lon,6), "city": city, "state": city_data["state"], "country": "India", "distance_km": distance, "duration_min": duration, "speed_kmph": speed, "fuel_consumed_l": round(distance * random.uniform(.04,.12),2), "traffic_level": traffic, "weather": weather, "fare": 0 if status == "Cancelled" else round(45 + distance * random.uniform(14,22),2), "payment_method": random.choice(["Cash","Card","UPI"]), "driver_rating": round(random.uniform(3.5,5),1), "passenger_rating": round(random.uniform(3.5,5),1), "ride_status": status, "vehicle_type": random.choices(["Sedan","SUV","Bike","Auto"],[35,20,25,20])[0], "peak_hour": event_time.weekday() < 5 and (7 <= event_time.hour <= 10 or 17 <= event_time.hour <= 21), "accident_reported": random.random() < .015}
