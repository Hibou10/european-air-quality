import json

from python.config.cities import CITIES
from python.extract.api_client import get_air_quality


def extract_all_cities():
    results = []

    for city in CITIES:
        data = get_air_quality(city)

        results.append({
            "city": city["city"],
            "country": city["country"],
            "data": data,
        })

    with open("raw_data/european_capitals.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    return results