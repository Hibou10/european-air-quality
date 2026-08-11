import requests


API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"


def get_air_quality(city):
    params = {
        "latitude": city["latitude"],
        "longitude": city["longitude"],
        "current": [
            "pm2_5",
            "pm10",
            "carbon_monoxide",
            "nitrogen_dioxide",
            "ozone",
        ],
        "timezone": "auto",
    }

    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()