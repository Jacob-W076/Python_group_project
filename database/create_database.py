import sqlite3
import pandas as pd
from pathlib import Path

# Define project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Read Excel file
excel_file = (
    BASE_DIR
    / "data_collection_cleaning"
    / "cleaned_weather_data.csv"
)

df = pd.read_csv(
    excel_file,
    na_values=["null", "no data", "NA", "N/A"]
)

# Rename columns
columns = {
    "Longitude (x)": "longitude",
    "Latitude (y)": "latitude",
    "Station Name": "station_name",
    "Climate ID": "climate_id",
    "Date/Time (LST)": "datetime",
    "Year": "year",
    "Month": "month",
    "Day": "day",
    "Time (LST)": "time",
    "Temp (°C)": "temperature",
    "Dew Point Temp (°C)": "dew_point",
    "Rel Hum (%)": "relative_humidity",
    "Precip. Amount (mm)": "precipitation",
    "Wind Dir (10s deg)": "wind_direction",
    "Wind Spd (km/h)": "wind_speed",
    "Visibility (km)": "visibility",
    "Stn Press (kPa)": "station_pressure",
    "Hmdx": "humidex",
    "Wind Chill": "wind_chill",
    "Weather": "weather_condition"
}

# Select and rename columns
df = df.reindex(columns=list(columns.keys())).rename(columns=columns)

# Convert date, time and identifier to strings
df["datetime"] = df["datetime"].astype(str)
df["time"] = df["time"].astype(str)
df["climate_id"] = df["climate_id"].astype(str)

# Define database path
db_path = BASE_DIR / "database" / "weather.db"

db_path.parent.mkdir(parents=True, exist_ok=True)

# Connect to SQLite
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Remove previous table to avoid duplicates
cursor.execute("DROP TABLE IF EXISTS weather")

# Create weather table
cursor.execute("""
CREATE TABLE weather (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    longitude REAL,
    latitude REAL,
    station_name TEXT NOT NULL,
    climate_id TEXT NOT NULL,
    datetime TEXT NOT NULL,
    year INTEGER,
    month INTEGER,
    day INTEGER,
    time TEXT,
    temperature REAL,
    dew_point REAL,
    relative_humidity REAL,
    precipitation REAL,
    wind_direction REAL,
    wind_speed REAL,
    visibility REAL,
    station_pressure REAL,
    humidex REAL,
    wind_chill REAL,
    weather_condition TEXT
)
""")

# Insert data into database
df.to_sql(
    "weather",
    conn,
    if_exists="append",
    index=False
)

conn.commit()

# Verify inserted records
cursor.execute("SELECT COUNT(*) FROM weather")
total_records = cursor.fetchone()[0]

print(f"Data inserted successfully.")
print(f"Total records: {total_records}")
print(f"Database location: {db_path}")

conn.close()