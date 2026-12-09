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
    try:
        with open(log_path, 'r') as file:
            log_data = json.load(file)
    except FileNotFoundError:
        log_data = []

    for item in new_results:
        log_data.append(item)

    with open(log_path, 'w') as final:
        json.dump(log_data, final, indent=2)

def summarise_log(log_path):
    with open(log_path, 'r') as file:
        records = json.load(file)

    total_records = len(records)
    if total_records == 0:
        summarise_dict_empty = {
            "total_records" : 0,
            "cities_tracked" : [],
            "latest_fetch" : None,
            "avg_temperature" : None,
        }
        return summarise_dict_empty
    latest_fetch = None
    temp_total = 0.0
    cities_list = []
    for elem in records:
        if elem["city"] not in cities_list:
            cities_list.append(elem["city"])
        
        if latest_fetch is None or elem["fetched_at"] > latest_fetch:
                latest_fetch = elem["fetched_at"]

        temp_total = temp_total + elem["weather"]["temperature"]
    
    cities_tracked = sorted(cities_list)

    avg_temperature = round(temp_total / total_records, 2)

    summarise_dict = {
        "total_records" : total_records,
        "cities_tracked" : cities_tracked,
        "latest_fetch" : latest_fetch,
        "avg_temperature" : avg_temperature,
    }

    return summarise_dict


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
