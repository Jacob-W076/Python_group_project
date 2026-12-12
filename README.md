# GROUP 07

### Dionisio Tejeda & Jacob Wichiciel

# Canada Weather Explorer
DAB111 group project. Collects official ECCC daily weather observations, cleans them with pandas, inserts them into one SQLite table using sqlite3, and serves searchable, paginated records through Flask.

## Setup
Run commands from the repository root using Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
```
Visit https://climate.weather.gc.ca/historical_data/search_historic_data_e.html and select daily stations for the listed cities. Verify daily coverage for 2021–2025 and copy the numeric StationID from each station's daily data URL into `data_collection/stations.csv`. Replace a city or adjust years if coverage is insufficient. The station IDs are intentionally blank until verified.

```sh
python data_collection/download_data.py
python data_processing/clean_data.py
python database/create_database.py
python website/app.py
```
Open http://127.0.0.1:8000/ in your browser. Search by city or page through all observations. The About page defines every variable. Missing measurements remain NULL; no invented observations are included. Check missing-value counts and station/date coverage before submission. Keep the generated database in the final repository if size permits. Source: Environment and Climate Change Canada Historical Climate Data (https://climate.weather.gc.ca/). Record the actual extraction date when downloading.
