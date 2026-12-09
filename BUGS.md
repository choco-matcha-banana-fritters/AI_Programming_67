List of bugs found in "weather.py"

Bug 1: 
How it was found: Ran weather.py and a SyntaxError appeared
Line 30: if response.status_code = 200:
            ^^^^^^^^^^^^^^^^^^^^
    SyntaxError: cannot assign to attribute here. Maybe you meant '==' instead of '='?
Solution: At line 30 changed "=" to "=="

Bug 2:
How it was found: Ran print(get_weather(-33.87, 151.21)) and returned "None". API error: 400. Noticed longitude and latitude values are misplaced
Solution: At line 23 and 24, swapped the value ""latitude": longitude," to ""latitude": latitude,"; and ""longitude": latitude," to ""longitude": longitude,"

Bug 3:
How it was found: Ran print(get_weather((-33.87, 151.21)) gives result 69.0 and realised temperature is Fahrenheit not Celsius.
Solution: At line 26 change ""temperature_unit": "fahrenheit"," to ""temperature_unit": "celsius","

Bug 4:
How it was found: Ran print(get_weather((-33.87, 151.21)) only gives temperature result of the current-weather dict, and not full current-weather dict (temperature, windspeed, winddirection, time, ...)
Solution: At line 32, remove ["temperature"] so it return full current-weather dict

Bug 5:
How it was found: At line 50, data is in list form as [data]
Solution: At line 50, change ""data": [data]" to ""data": data"
