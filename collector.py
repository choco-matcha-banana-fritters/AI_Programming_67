# Note: weather.py contains the original (buggy) code
# Replace the contents of weather.py with your debugged code
# before attempting this task

import json
from datetime import datetime, timezone

from weather import get_weather

def fetch_all_cities(cities):
# Your code here
    results = []
    for city in cities:
        lat = city["lat"]
        lon = city["lon"]
        weather_data = get_weather(lat, lon)
        if weather_data is not None:
            data = {
                "city" : city["name"],
                "fetched_at" : datetime.now(timezone.utc).isoformat(),
                "weather" : weather_data,
            }
            results.append(data)
    return results

def update_log(log_path, new_results):
    log_data = []

    for item in new_results:
        log_data.append(item)

    with open(log_path, 'w') as final:
        json.dump(log_data, final, indent=2)

# Example test
if __name__ == "__main__":
    cities = [
        {"name": "Sydney",    "lat": -33.87, "lon": 151.21},
        {"name": "Melbourne", "lat": -37.81, "lon": 144.96},
    ]
 
    results = fetch_all_cities(cities)
    print(f"Fetched {len(results)} of {len(cities)} cities.")
 
    update_log("weather_log.json", results)
    print("Log updated: weather_log.json")
 
    print(json.dumps(summarise_log("weather_log.json"), indent=2))
