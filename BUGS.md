List of bugs found in "weather.py"

Bug 1: 
How it was found out: Ran "weather.py" and a SyntaxError appeared
Line 30: if response.status_code = 200:
            ^^^^^^^^^^^^^^^^^^^^
    SyntaxError: cannot assign to attribute here. Maybe you meant '==' instead of '='?
Solution: Changed "=" to "=="

