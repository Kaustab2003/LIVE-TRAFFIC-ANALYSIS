# Running PostgreSQL Queries from VS Code

This guide explains how to connect VS Code to the local `traffic_analytics` PostgreSQL database and run the SQL files in this folder.

## Option 1: Use the VS Code integrated terminal

This is the recommended method because it uses PostgreSQL's official command-line client, `psql`.

### Connect to PostgreSQL

1. Open the project folder in VS Code.
2. Select **Terminal** → **New Terminal**.
3. Run the following command. Enter your PostgreSQL password when prompted.

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -d traffic_analytics -h localhost -p 5432
```

If the connection succeeds, PostgreSQL displays a prompt similar to:

```text
traffic_analytics=#
```

You can now run any SQL query. Every query must end with a semicolon.

```sql
SELECT COUNT(*) FROM staging.stg_trip_events;
SELECT COUNT(*) FROM clean.clean_trip_events;
SELECT COUNT(*) FROM warehouse.fact_trip;
```

Exit PostgreSQL when finished:

```sql
\q
```

> If PostgreSQL is installed in a different location or version, change the `psql.exe` path accordingly.

### Run the project SQL files

After connecting with `psql`, run files using `\i` in this order:

```sql
\i sql/01_staging.sql
\i sql/02_cleaning.sql
\i sql/03_dimensions.sql
\i sql/04_fact.sql
\i sql/05_views.sql
```

You can also execute one SQL file directly from the VS Code PowerShell terminal:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -d traffic_analytics -f .\sql\05_views.sql
```

## Option 2: Use a VS Code database extension

For a graphical database explorer inside VS Code, install these extensions from the **Extensions** panel:

- `SQLTools`
- `SQLTools PostgreSQL/Cockroach Driver`

### Create the connection

1. Press `Ctrl + Shift + P`.
2. Run **SQLTools: Add New Connection**.
3. Choose PostgreSQL.
4. Use these settings:

   ```text
   Host: localhost
   Port: 5432
   Database: traffic_analytics
   Username: postgres
   Password: your PostgreSQL password
   ```

5. Test the connection and save it.
6. Open a `.sql` file, select a query, then use SQLTools' execute/run-query command.

## SQL files in this project

| File | Purpose |
| --- | --- |
| `01_staging.sql` | Creates the database schemas, raw staging table, and ETL checkpoint table. |
| `02_cleaning.sql` | Validates, standardizes, and de-duplicates staging data. |
| `03_dimensions.sql` | Creates warehouse dimension tables. |
| `04_fact.sql` | Creates and loads the warehouse fact table and dimensions. |
| `05_views.sql` | Creates the Power BI analytics views. |

## Important: normal project workflow

You do not usually need to run all five SQL files manually. The Python ETL runs them in the correct order:

```powershell
python etl\incremental_etl.py
```

Use manual SQL execution primarily for learning, validation, debugging, or developing new queries.

## Useful validation queries

### Check data counts

```sql
SELECT COUNT(*) AS staging_rows FROM staging.stg_trip_events;
SELECT COUNT(*) AS clean_rows FROM clean.clean_trip_events;
SELECT COUNT(*) AS warehouse_trips FROM warehouse.fact_trip;
```

### City-level performance

```sql
SELECT *
FROM warehouse.vw_city_daily_metrics
ORDER BY calendar_date DESC, revenue DESC;
```

### Traffic by hour

```sql
SELECT *
FROM warehouse.vw_traffic_hourly_metrics
ORDER BY calendar_date DESC, hour;
```

### Revenue and speed by city

```sql
SELECT
    city,
    COUNT(*) AS completed_trips,
    ROUND(SUM(fare), 2) AS total_revenue,
    ROUND(AVG(speed_kmph), 2) AS average_speed_kmph
FROM warehouse.vw_trip_analytics
WHERE ride_status = 'Completed'
GROUP BY city
ORDER BY total_revenue DESC;
```

## Security note

Do not write your database password in a `.sql` file and do not commit credentials to GitHub. Store application credentials only in the project-root `.env` file, which is ignored by Git.
