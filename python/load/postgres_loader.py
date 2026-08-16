import json

from sqlalchemy import text

from python.config.database import engine


def test_database_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar()


def load_all_cities():

    # 1. JSON-Datei mit allen 45 Hauptstädten lesen
    with open("raw_data/european_capitals.json", "r", encoding="utf-8") as file:
        cities = json.load(file)

    print("Cities found:", len(cities))

    # 2. SQL INSERT vorbereiten
    insert_query = text("""
        INSERT INTO raw.air_quality_measurements (
            city,
            country,
            latitude,
            longitude,
            pm25,
            pm10,
            carbon_monoxide,
            nitrogen_dioxide,
            ozone,
            measurement_time
        )
        VALUES (
            :city,
            :country,
            :latitude,
            :longitude,
            :pm25,
            :pm10,
            :carbon_monoxide,
            :nitrogen_dioxide,
            :ozone,
            :measurement_time
        )
        ON CONFLICT ON CONSTRAINT uq_air_quality_city_time
    DO NOTHING
    """)

    # 3. Verbindung zu PostgreSQL öffnen
    with engine.begin() as connection:

         # Alten Snapshot löschen
        connection.execute(
            text("DELETE FROM raw.air_quality_measurements")
        )

        # 4. Alle 45 Städte nacheinander durchgehen
        for city_entry in cities:

            data = city_entry["data"]
            current = data["current"]

            values = {
                "city": city_entry["city"],
                "country": city_entry["country"],
                "latitude": data["latitude"],
                "longitude": data["longitude"],
                "pm25": current["pm2_5"],
                "pm10": current["pm10"],
                "carbon_monoxide": current["carbon_monoxide"],
                "nitrogen_dioxide": current["nitrogen_dioxide"],
                "ozone": current["ozone"],
                "measurement_time": current["time"],
            }

            # 5. Aktuelle Stadt in PostgreSQL einfügen
            connection.execute(insert_query, values)

    print("All 45 cities loaded successfully.")