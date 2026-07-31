CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS clean;
CREATE SCHEMA IF NOT EXISTS warehouse;

CREATE TABLE IF NOT EXISTS staging.stg_trip_events (
  staging_id BIGSERIAL PRIMARY KEY, trip_id TEXT NOT NULL, event_timestamp TIMESTAMP NOT NULL,
  driver_id TEXT, passenger_id TEXT, vehicle_id TEXT, pickup_latitude NUMERIC(9,6), pickup_longitude NUMERIC(9,6), drop_latitude NUMERIC(9,6), drop_longitude NUMERIC(9,6),
  city TEXT, state TEXT, country TEXT, distance_km NUMERIC(8,2), duration_min INTEGER, speed_kmph NUMERIC(8,2), fuel_consumed_l NUMERIC(8,2), traffic_level TEXT, weather TEXT,
  fare NUMERIC(10,2), payment_method TEXT, driver_rating NUMERIC(2,1), passenger_rating NUMERIC(2,1), ride_status TEXT, vehicle_type TEXT, peak_hour BOOLEAN, accident_reported BOOLEAN,
  source_file TEXT NOT NULL, source_row_number BIGINT NOT NULL, loaded_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (source_file, source_row_number)
);
CREATE INDEX IF NOT EXISTS ix_stg_trip_events_trip_id ON staging.stg_trip_events(trip_id);

CREATE TABLE IF NOT EXISTS staging.etl_file_checkpoint (
  source_file TEXT PRIMARY KEY, last_row_number BIGINT NOT NULL DEFAULT 0, updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
