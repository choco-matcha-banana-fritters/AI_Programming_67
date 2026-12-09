import json
from datetime import datetime, timezone

# Your code here
def generate_report(log_path, output_path):
    try:
        with open(log_path, "r") as file:
            records = json.load(file)
    except FileNotFoundError:
        records = []

    generated_time = datetime.now(timezone.utc).isoformat()
    total_records = len(records)
    cities = []
    timestamps = []
    rows = ""

    for elem in records:
        city = elem.get("city")
        fetched_at = elem.get("fetched_at")
        weather = elem.get("weather")

        if city is None or fetched_at is None or not isinstance(weather, dict):
            continue

        temperature = weather.get("temperature")
        windspeed = weather.get("windspeed")
        weathercode = weather.get("weathercode")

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
    
    sorted_cities = sorted(cities)
    cities_tracked = ""
    for city in sorted_cities:
        if cities_tracked == "":
            cities_tracked = city
        else:
            cities_tracked = cities_tracked+","+city
    if cities_tracked == "":
        cities_tracked = "None"

    sorted_timestamps = sorted(timestamps)
    if len(sorted_timestamps) > 0:
        start = sorted_timestamps[0]
        end = sorted_timestamps[-1]
        date_range = f"{start} to {end}"
    else:
        date_range = "None"

    html_content = f"""<!DOCTYPE html>
<html>
    <head>
    <meta charset="UTF-8">
    <meta name="generation_timestamp" content="Generation timestamp: {generated_time}">
    </head>
    <body>
    <h1>Summary - {generated_time}</h1>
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

    with open(output_path, "w") as final:
        final.write(html_content)


# Example test

if __name__ == "__main__":
    generate_report("weather_log.json", "weather_report.html")
    print("Report written to weather_report.html")
