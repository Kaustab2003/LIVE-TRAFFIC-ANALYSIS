CREATE TABLE IF NOT EXISTS warehouse.dim_time (time_key BIGINT PRIMARY KEY, full_timestamp TIMESTAMP UNIQUE NOT NULL, calendar_date DATE NOT NULL, year SMALLINT NOT NULL, month SMALLINT NOT NULL, month_name TEXT NOT NULL, day SMALLINT NOT NULL, hour SMALLINT NOT NULL, day_of_week TEXT NOT NULL, is_weekend BOOLEAN NOT NULL);
CREATE TABLE IF NOT EXISTS warehouse.dim_driver (driver_key BIGSERIAL PRIMARY KEY, driver_id TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS warehouse.dim_passenger (passenger_key BIGSERIAL PRIMARY KEY, passenger_id TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS warehouse.dim_location (location_key BIGSERIAL PRIMARY KEY, city TEXT NOT NULL, state TEXT NOT NULL, country TEXT NOT NULL, pickup_latitude NUMERIC(9,6) NOT NULL, pickup_longitude NUMERIC(9,6) NOT NULL, drop_latitude NUMERIC(9,6) NOT NULL, drop_longitude NUMERIC(9,6) NOT NULL, UNIQUE(city,state,country,pickup_latitude,pickup_longitude,drop_latitude,drop_longitude));
CREATE TABLE IF NOT EXISTS warehouse.dim_vehicle (vehicle_key BIGSERIAL PRIMARY KEY, vehicle_id TEXT NOT NULL, vehicle_type TEXT NOT NULL, UNIQUE(vehicle_id,vehicle_type));
CREATE TABLE IF NOT EXISTS warehouse.dim_weather (weather_key SMALLSERIAL PRIMARY KEY, weather TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS warehouse.dim_traffic (traffic_key SMALLSERIAL PRIMARY KEY, traffic_level TEXT UNIQUE NOT NULL);
