from flask import Flask, render_template, request
import sqlite3
from pathlib import Path

app = Flask(__name__)

# Database path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "weather.db"

# Allowed search columns
SEARCH_COLUMNS = [
    "station_name",
    "climate_id",
    "datetime",
    "year",
    "month",
    "day",
    "temperature",
    "dew_point",
    "relative_humidity",
    "precipitation",
    "wind_speed",
    "wind_direction",
    "station_pressure"
]


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Data page
@app.route("/data")
def data():

    # Get search parameters
    column = request.args.get("column", "station_name")
    value = request.args.get("value", "").strip()

    conn = get_db_connection()

    # Get all database columns
    columns = [
        row["name"]
        for row in conn.execute("PRAGMA table_info(weather)")
    ]

    # Search records
    if column in SEARCH_COLUMNS and value:
        records = conn.execute(
            f"SELECT * FROM weather WHERE {column} = ? ORDER BY datetime",
            (value,)
        ).fetchall()

    # Display all records
    else:
        records = conn.execute(
            "SELECT * FROM weather ORDER BY datetime"
        ).fetchall()

    conn.close()

    return render_template(
        "data.html",
        records=records,
        columns=columns,
        search_columns=SEARCH_COLUMNS,
        selected_column=column,
        search_value=value
    )


# About page
@app.route("/about")
def about():
    return render_template("about.html")


# Start Flask server
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)