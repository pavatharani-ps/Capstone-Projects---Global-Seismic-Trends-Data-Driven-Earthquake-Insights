import requests
import pymysql
import pandas as pd
from datetime import datetime

# USGS API
url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# MySQL connection
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="db12345",
    database="earthquake_insights"
)
cursor = connection.cursor()

# INSERT query
insert_query = """
INSERT INTO earthquakes (
    id, description, time, updated, latitude, longitude, depth_km,
    mag, magType, place, status, tsunami, sig, net, nst, dmin,
    rms, gap, magError, depthError, magNst,
    locationSource, magSource, types, ids, sources, eventType
) VALUES (
    %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s
)
ON DUPLICATE KEY UPDATE
updated = VALUES(updated),
mag = VALUES(mag);
"""

start_year = datetime.now().year - 5
end_year = datetime.now().year

for year in range(start_year, end_year + 1):
    for month in range(1, 13):

        start_date = f"{year}-{month:02d}-01"
        end_date = f"{year}-{month+1:02d}-01" if month < 12 else f"{year+1}-01-01"

        params = {
            "format": "geojson",
            "starttime": start_date,
            "endtime": end_date,
            "minmagnitude": 3
        }

        response = requests.get(url, params=params)
        data = response.json()

        for f in data["features"]:
            p = f["properties"]
            g = f["geometry"]["coordinates"]

            values = (
                f.get("id"),
                p.get("title"),
                pd.to_datetime(p.get("time"), unit="ms"),
                pd.to_datetime(p.get("updated"), unit="ms"),
                g[1] if g else None,
                g[0] if g else None,
                g[2] if g else None,
                
                p.get("mag"),
                p.get("magType"),
                p.get("place"),
                p.get("status"),
                p.get("tsunami"),
                p.get("sig"),
                p.get("net"),
                p.get("nst"),
                p.get("dmin"),
                p.get("rms"),
                p.get("gap"),
                p.get("magError"),
                p.get("depthError"),
                p.get("magNst"),
                p.get("locationSource"),
                p.get("magSource"),
                p.get("types"),
                p.get("ids"),
                p.get("sources"),
                p.get("type")
            )

            cursor.execute(insert_query, values)

        connection.commit()
        print(f"✅ Inserted data for {start_date}")

cursor.close()
connection.close()
print("🎉 All earthquake data inserted into MySQL")
