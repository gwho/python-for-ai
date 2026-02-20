"""
BEGINNER WEATHER API TUTORIAL
==============================

This tutorial will guide you through building a weather fetching function step by step.
Each step builds on the previous one, starting from the absolute basics.

Run this file with: python weather_tutorial.py
Or comment/uncomment sections to try each step individually.
"""

import requests

print("=" * 60)
print("WEATHER API TUTORIAL - STEP BY STEP")
print("=" * 60)

# ==============================================================================
# STEP 1: Simple Function - The Foundation
# ==============================================================================
print("\n--- STEP 1: Simple Function ---")
print("Learning: How to define a function, pass parameters, and call it")

# A function is a reusable block of code
# "def" means "define a function"
# The function name is followed by parentheses with parameters (inputs)
def greet_location(city_name):
    """This is a docstring - it describes what the function does."""
    # This code runs when the function is called
    print(f"Hello from {city_name}!")

# Now we call (use) the function with different inputs
greet_location("Paris")
greet_location("Tokyo")

# TRY IT: Change "Paris" to your city and run the file!


# ==============================================================================
# STEP 2: Return Values - Getting Data Back
# ==============================================================================
print("\n--- STEP 2: Return Values ---")
print("Learning: How to use 'return' to get data back from a function")

# Instead of printing, we can "return" a value
# This lets us store the result and use it later
def calculate_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit  # Send this value back to whoever called the function

# Store the result in a variable
temp_f = calculate_fahrenheit(25)
print(f"25°C is {temp_f}°F")

# We can use the result in other calculations
temp_f2 = calculate_fahrenheit(0)
print(f"0°C is {temp_f2}°F")

# TRY IT: Convert your favorite temperature from Celsius to Fahrenheit!


# ==============================================================================
# STEP 3: Build URL String - Preparing the API Request
# ==============================================================================
print("\n--- STEP 3: Build URL String ---")
print("Learning: How to use f-strings to build URLs with variables")

# An API URL is like a web address that gives us data instead of a webpage
# We use f-strings (f"...") to insert variables into strings
def build_weather_url(latitude, longitude):
    """Create the API URL for given coordinates."""
    # The f before the quote makes this an f-string
    # Variables in {curly braces} get replaced with their values
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    return url

# Paris coordinates
paris_url = build_weather_url(48.85, 2.35)
print(f"Paris API URL: {paris_url}")

# Tokyo coordinates
tokyo_url = build_weather_url(35.68, 139.69)
print(f"Tokyo API URL: {tokyo_url}")

# TRY IT: Look at the URLs - see how the numbers were inserted?


# ==============================================================================
# STEP 4: Make Your First API Request - Talking to the Internet
# ==============================================================================
print("\n--- STEP 4: Make Your First API Request ---")
print("Learning: How to use requests.get() to fetch data from the internet")

# requests.get() sends a request to a website and gets data back
def fetch_raw_weather(lat, lon):
    """Fetch weather data and return the raw response."""
    # Build the URL using our function from Step 3
    url = build_weather_url(lat, lon)
    
    # requests.get() contacts the website and gets the response
    # This is like opening a webpage, but we get the data instead
    response = requests.get(url, timeout=10)  # Wait max 10 seconds
    
    # response.text gives us the raw text that came back
    return response.text

# Get weather for Paris
raw_data = fetch_raw_weather(48.85, 2.35)
print("Raw API response (first 200 characters):")
print(raw_data[:200] + "...")

# TRY IT: Notice it looks messy? That's JSON format - we'll parse it next!


# ==============================================================================
# STEP 5: Convert JSON to Dictionary - Making Data Useful
# ==============================================================================
print("\n--- STEP 5: Convert JSON to Dictionary ---")
print("Learning: How to convert JSON into a Python dictionary")

# JSON is a text format for data (like "name": "value")
# Python has dictionaries that work the same way
def fetch_weather_dict(lat, lon):
    """Fetch weather data and return as a Python dictionary."""
    url = build_weather_url(lat, lon)
    response = requests.get(url, timeout=10)
    
    # .json() converts the JSON text into a Python dictionary
    # A dictionary is like a real dictionary: you look up a "key" to get a "value"
    data = response.json()
    
    return data

# Get weather as a dictionary
weather_data = fetch_weather_dict(48.85, 2.35)
print("Available keys in the response:")
print(list(weather_data.keys()))  # Show what data we can access

# TRY IT: See the keys? They are like labels for different pieces of data!


# ==============================================================================
# STEP 6: Extract Specific Data - Getting What We Need
# ==============================================================================
print("\n--- STEP 6: Extract Specific Data ---")
print("Learning: How to navigate nested dictionaries to extract values")

# Dictionaries can contain other dictionaries (nested structure)
# We use ["key"] to access values, like data["temperature"]
def get_temperature_simple(lat, lon):
    """Get just the temperature from the weather data."""
    # Get the full dictionary
    data = fetch_weather_dict(lat, lon)
    
    # data["current_weather"] gets us a smaller dictionary inside
    # Then ["temperature"] gets the actual temperature value
    temperature = data["current_weather"]["temperature"]
    
    return temperature

# Get temperature for different cities
paris_temp = get_temperature_simple(48.85, 2.35)
london_temp = get_temperature_simple(51.50, -0.12)

print(f"Paris temperature: {paris_temp}°C")
print(f"London temperature: {london_temp}°C")

# TRY IT: Try coordinates for your city! (You can Google "city name coordinates")


# ==============================================================================
# STEP 7: Add Safety Checks - Preventing Crashes
# ==============================================================================
print("\n--- STEP 7: Add Safety Checks ---")
print("Learning: How to check if data exists before accessing it")

# What if the API doesn't send the data we expect? The program will crash!
# We use "if" statements to check first
def get_temperature_safe(lat, lon):
    """Get temperature with safety checks."""
    data = fetch_weather_dict(lat, lon)
    
    # Check if "current_weather" exists in the dictionary
    # "in" checks if a key exists
    if "current_weather" not in data:
        print("Warning: No current_weather in response!")
        return None  # Return None means "no value"
    
    # Get the current_weather dictionary
    current_weather = data["current_weather"]
    
    # Check if "temperature" exists inside current_weather
    if "temperature" not in current_weather:
        print("Warning: No temperature in current_weather!")
        return None
    
    # If we got here, the data exists and is safe to access
    return current_weather["temperature"]

# Test it
temp = get_temperature_safe(48.85, 2.35)
if temp is not None:  # Check if we got a valid temperature
    print(f"Temperature (with safety checks): {temp}°C")
else:
    print("Could not get temperature")

# TRY IT: The checks prevent crashes if the API changes or has problems!


# ==============================================================================
# STEP 8: Handle Errors - Dealing with Network Problems
# ==============================================================================
print("\n--- STEP 8: Handle Errors ---")
print("Learning: How to use try/except to handle errors gracefully")

# Sometimes the internet connection fails, or the API is down
# "try/except" lets us handle these errors without crashing
def get_temperature_robust(lat, lon):
    """Get temperature with full error handling."""
    
    # try: means "try to run this code"
    try:
        url = build_weather_url(lat, lon)
        # timeout=5 means give up after 5 seconds
        response = requests.get(url, timeout=5)
        
        # raise_for_status() will cause an error if the website returned an error
        # (like 404 Not Found or 500 Server Error)
        response.raise_for_status()
        
        data = response.json()
        
        # Safety checks from Step 7
        if "current_weather" not in data:
            print("Warning: No weather data in response")
            return None
        
        if "temperature" not in data["current_weather"]:
            print("Warning: No temperature in weather data")
            return None
        
        return data["current_weather"]["temperature"]
    
    # If the request takes too long, this catches the timeout error
    except requests.exceptions.Timeout:
        print("Error: Request timed out (took too long)")
        return None
    
    # If there's any other network error, this catches it
    except requests.exceptions.RequestException as e:
        print(f"Error: Could not fetch weather data - {e}")
        return None

# Test the robust version
print("\nTesting robust version:")
temp = get_temperature_robust(48.85, 2.35)
if temp is not None:
    print(f"Temperature: {temp}°C")
else:
    print("Failed to get temperature")

# Test with invalid coordinates to see error handling
print("\nTesting with impossible coordinates:")
temp_invalid = get_temperature_robust(999, 999)  # Invalid coordinates


# ==============================================================================
# BONUS: Complete Example - All Steps Combined
# ==============================================================================
print("\n" + "=" * 60)
print("BONUS: COMPLETE EXAMPLE")
print("=" * 60)

def fetch_weather_complete(latitude, longitude):
    """
    Complete weather fetching function with all features:
    - Builds URL
    - Fetches data
    - Handles errors
    - Validates data
    - Returns temperature or None
    """
    try:
        # Build URL
        url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
        
        # Fetch data with timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Parse JSON
        data = response.json()
        
        # Validate data exists
        if "current_weather" not in data or "temperature" not in data["current_weather"]:
            print(f"Warning: Weather data not found for coordinates ({latitude}, {longitude})")
            return None
        
        # Return temperature
        return data["current_weather"]["temperature"]
    
    except requests.exceptions.Timeout:
        print("Error: Request timed out")
        return None
    
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

# Test with multiple cities
print("\nFetching weather for multiple cities:")
cities = {
    "Paris": (48.85, 2.35),
    "London": (51.50, -0.12),
    "Tokyo": (35.68, 139.69),
    "New York": (40.71, -74.00)
}

for city_name, (lat, lon) in cities.items():
    temp = fetch_weather_complete(lat, lon)
    if temp is not None:
        print(f"{city_name}: {temp}°C")
    else:
        print(f"{city_name}: Could not fetch temperature")


# ==============================================================================
# YOUR TURN!
# ==============================================================================
print("\n" + "=" * 60)
print("NOW IT'S YOUR TURN!")
print("=" * 60)
print("""
Here's what you can try:

1. Change the city coordinates and run the file again
2. Add a function that converts temperature to Fahrenheit
3. Try to extract other data like wind speed or weather code
4. Add a function that gets weather for your hometown
5. Create a function that compares temperatures of two cities
6. Add more error messages to help debug problems

Remember: The best way to learn is to experiment!
Break things, fix them, and see what happens!
""")
