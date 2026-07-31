CREATE TABLE IF NOT EXISTS clean.clean_trip_events (
  trip_id TEXT PRIMARY KEY, event_timestamp TIMESTAMP NOT NULL, driver_id TEXT NOT NULL, passenger_id TEXT NOT NULL, vehicle_id TEXT NOT NULL,
  pickup_latitude NUMERIC(9,6) NOT NULL, pickup_longitude NUMERIC(9,6) NOT NULL, drop_latitude NUMERIC(9,6) NOT NULL, drop_longitude NUMERIC(9,6) NOT NULL,
  city TEXT NOT NULL, state TEXT NOT NULL, country TEXT NOT NULL, distance_km NUMERIC(8,2) NOT NULL, duration_min INTEGER NOT NULL, speed_kmph NUMERIC(8,2) NOT NULL,
  fuel_consumed_l NUMERIC(8,2) NOT NULL, traffic_level TEXT NOT NULL, weather TEXT NOT NULL, fare NUMERIC(10,2) NOT NULL, payment_method TEXT NOT NULL,
  driver_rating NUMERIC(2,1) NOT NULL, passenger_rating NUMERIC(2,1) NOT NULL, ride_status TEXT NOT NULL, vehicle_type TEXT NOT NULL, peak_hour BOOLEAN NOT NULL, accident_reported BOOLEAN NOT NULL,
  cleaned_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

INSERT INTO clean.clean_trip_events
SELECT DISTINCT ON (upper(trim(trip_id))) upper(trim(trip_id)), event_timestamp, upper(trim(driver_id)), upper(trim(passenger_id)), upper(trim(vehicle_id)), pickup_latitude, pickup_longitude, drop_latitude, drop_longitude,
  initcap(trim(city)), initcap(trim(state)), initcap(trim(country)), distance_km, duration_min, speed_kmph, fuel_consumed_l, initcap(trim(traffic_level)), initcap(trim(weather)), fare, initcap(trim(payment_method)), driver_rating, passenger_rating, initcap(trim(ride_status)), initcap(trim(vehicle_type)), peak_hour, accident_reported
FROM staging.stg_trip_events
WHERE trip_id IS NOT NULL AND event_timestamp IS NOT NULL AND driver_id IS NOT NULL AND passenger_id IS NOT NULL AND vehicle_id IS NOT NULL
  AND pickup_latitude BETWEEN -90 AND 90 AND drop_latitude BETWEEN -90 AND 90 AND pickup_longitude BETWEEN -180 AND 180 AND drop_longitude BETWEEN -180 AND 180
  AND distance_km > 0 AND duration_min > 0 AND speed_kmph > 0 AND fare >= 0 AND driver_rating BETWEEN 1 AND 5 AND passenger_rating BETWEEN 1 AND 5
  AND traffic_level ILIKE ANY (ARRAY['low','medium','high']) AND ride_status ILIKE ANY (ARRAY['completed','cancelled','in progress'])
ORDER BY upper(trim(trip_id)), loaded_at DESC
ON CONFLICT (trip_id) DO UPDATE SET event_timestamp = EXCLUDED.event_timestamp, cleaned_at = now();
