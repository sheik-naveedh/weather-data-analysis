import requests
import pandas as pd
import os
from datetime import datetime, timedelta

API_KEY = "8e8f7df424434fe0a6b125732262401"

CITIES = {
    "houston": "Houston,Texas,USA",
    "london": "London,UK",
    "pune": "Pune,India",
    "chennai": "Chennai,India"
}
START_DATE = datetime(2023, 1, 1)
DAYS = 30

BASE_URL = "https://api.worldweatheronline.com/premium/v1/weather.ashx"


def fetch_monthly_climate(city, location):
    params = {
        "q": location,
        "key": API_KEY,
        "format": "json",
        "mca": "yes"
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    months = data["data"]["ClimateAverages"][0]["month"]
    records = []

    for m in months:
        record = {
            "city": city,
            "month": m["name"],
            "avg_min_temp_c": float(m["avgMinTemp"]),
            "abs_max_temp_c": float(m["absMaxTemp"]),
            "avg_daily_rainfall_mm": float(m["avgDailyRainfall"])

        }
        records.append(record)

    return pd.DataFrame(records)

for city, location in CITIES.items():
    print(f"Downloading monthly climate data for {city}...")
    df = fetch_monthly_climate(city, location)
    df.to_csv(f"{city}_monthly_climate.csv", index=False)
    print(f"Saved data/raw/{city}_monthly_climate.csv")

print("Monthly climate data download completed.")


