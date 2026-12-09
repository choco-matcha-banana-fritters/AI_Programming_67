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

    for elem in records:
        city = elem["city"]
        fetched_at = elem["fetched_at"]
        weather = elem["weather"]
        temperature = elem["weather"]["temperature"]
        windspeed = elem["weather"]["windspeed"]
        weathercode = elem["weather"]["weathercode"]

        if city not in cities:
            cities.append(city)

        if not len(cities) > 0:
            cities_tracked = "None"
        else:
            cities_tracked = cities

        timestamps.append(fetched_at)
        sorted_timestamps = sorted(timestamps)
        if len(sorted_timestamps) > 0:
            start = sorted_timestamps[0]
            end = sorted_timestamps[-1]
            date_range = start + "to" + end
        else:
            date_range = "None"

        weathercode_description = f"Weather code is {weathercode}"

        row = "<tr>"
        row += "<td>" + city + "</td>"
        row += "<td>" + fetched_at + "</td>"
        row += "<td>" + temperature + "</td>"
        row += "<td>" + windspeed + "</td>"
        row += "<td>" + weathercode_description + "</td>"
        rows += row

    html_content = f"""<!DOCTYPE html>
<html>
    <head>
    <meta charset="UTF-8">
    <meta name="generation_timestamp" content="Generation timestamp: {generated_time}">
    </head>
    <body>
    <h1>Summary</h1>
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
