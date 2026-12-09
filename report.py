import json
import os
from datetime import datetime, timezone


def generate_report(log_path, output_path):
    try:
        with open(log_path, "r") as file:
            records = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        records = []

    if not isinstance(records, list):
        records = []

    generated_time = datetime.now(timezone.utc).isoformat()
    cities = []
    timestamps = []
    rows = ""
    valid_count = 0

    for elem in records:
        if not isinstance(elem, dict):
            continue

        city = elem.get("city")
        fetched_at = elem.get("fetched_at")
        weather = elem.get("weather")

        if city is None or fetched_at is None or not isinstance(weather, dict):
            continue

        temperature = weather.get("temperature")
        windspeed = weather.get("windspeed")
        weathercode = weather.get("weathercode")

        if temperature is None or windspeed is None or weathercode is None:
            continue

        valid_count += 1

        if city not in cities:
            cities.append(city)

        timestamps.append(fetched_at)

        weathercode_description = f"Weather code is {weathercode}"

        row = "<tr>"
        row += "<td>" + str(city) + "</td>"
        row += "<td>" + str(fetched_at) + "</td>"
        row += "<td>" + str(temperature) + "</td>"
        row += "<td>" + str(windspeed) + "</td>"
        row += "<td>" + str(weathercode_description) + "</td>"
        row += "</tr>\n"
        rows += row

    total_records = valid_count

    sorted_cities = sorted(str(c) for c in cities)
    cities_tracked = ""
    for city in sorted_cities:
        if cities_tracked == "":
            cities_tracked = city
        else:
            cities_tracked = cities_tracked + ", " + city
    if cities_tracked == "":
        cities_tracked = "None"

    sorted_timestamps = sorted(str(t) for t in timestamps)
    if len(sorted_timestamps) > 0:
        start = sorted_timestamps[0]
        end = sorted_timestamps[-1]
        date_range = start + " to " + end
    else:
        date_range = "None"

    html_content = f"""<!DOCTYPE html>
<html>
    <head>
    <meta charset="UTF-8">
    <meta name="generation_timestamp" content="Generation timestamp: {generated_time}">
    </head>
    <body>
    <h1>Weather Report ({generated_time})</h1>
    <h2>Summary</h2>
    <p>Total records: {total_records}</p>
    <p>Cities tracked: {cities_tracked}</p>
    <p>Date range: {date_range}</p>

    <table>
        <tr>
            <th>City</th>
            <th>Timestamp</th>
            <th>Temperature</th>
            <th>Windspeed</th>
            <th>Weathercode Description</th>
        </tr>
    {rows}
    </table>
    </body>
</html>
"""

    parent_dir = os.path.dirname(output_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(output_path, "w") as final:
        final.write(html_content)


if __name__ == "__main__":
    generate_report("weather_log.json", "weather_report.html")
    print("Report written to weather_report.html")
