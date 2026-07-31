# Power BI dashboard

Connect Power BI Desktop to PostgreSQL and select `warehouse.vw_trip_analytics`, `warehouse.vw_city_daily_metrics`, and `warehouse.vw_traffic_hourly_metrics`.

Create these report pages:

1. **Executive overview:** completed trips, revenue, average speed, accident count, with date/city slicers.
2. **Traffic operations:** hourly trip volume by traffic level and average speed by hour.
3. **City performance:** city revenue, completed trips, cancellation rate, and a map using city/coordinates.
4. **Ride quality:** driver/passenger rating distributions and vehicle-type performance.

Refresh the dataset after the scheduled pipeline runs. Do not commit `.pbix` files containing production credentials.
