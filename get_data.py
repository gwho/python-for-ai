import requests
import pandas as pd
from datetime import datetime, timedelta
from typing import TypedDict, List, Optional

# 1. Define the structure of our data using TypedDict
class DailyMetrics(TypedDict):
    time: List[str]
    temperature_2m_max: List[float]
    temperature_2m_min: List[float]

class WeatherResponse(TypedDict):
    latitude: float
    longitude: float
    daily: DailyMetrics

# Constants
API_URL = "https://api.open-meteo.com/v1/forecast"
PARIS_COORDS = {"latitude": 48.85, "longitude": 2.35}

def fetch_weather_data(lat: float, lon: float) -> Optional[WeatherResponse]:
    """
    Fetches weather data and returns it typed as WeatherResponse.
    """
    # Calculate dates
    today = datetime.now()
    week_ago = today - timedelta(days=7)
    
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": week_ago.strftime("%Y-%m-%d"),
        "end_date": today.strftime("%Y-%m-%d"),
        "daily": "temperature_2m_max,temperature_2m_min"
    }

    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()
        
        # We cast the JSON to our TypedDict
        # (Runtime validation doesn't happen automatically in Python, 
        # but IDEs/Linters will now know the structure)
        data: WeatherResponse = response.json()
        return data
        
    except requests.RequestException as e:
        print(f"Error: {e}")
        return None

def process_to_dataframe(data: WeatherResponse) -> pd.DataFrame:
    """
    Takes a WeatherResponse TypedDict and converts it to a DataFrame.
    """
    daily = data['daily']
    
    # TypedDict gives us autocomplete on 'daily' keys here!
    df = pd.DataFrame({
        'date': daily['time'],
        'max_temp': daily['temperature_2m_max'],
        'min_temp': daily['temperature_2m_min']
    })
    
    df['date'] = pd.to_datetime(df['date'])
    return df

if __name__ == "__main__":
    print("Fetching data...")
    weather_data = fetch_weather_data(**PARIS_COORDS)
    
    if weather_data:
        # Accessing keys is safe and autocompleted
        print(f"Data for coords: {weather_data['latitude']}, {weather_data['longitude']}")
        
        df = process_to_dataframe(weather_data)
        print("\nProcessed Dataframe:")
        print(df)
