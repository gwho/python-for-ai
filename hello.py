# # import requests

# # # Download a webpage
# # response = requests.get('https://api.github.com')
# # print(response.status_code) 
# # print("Hello world")

# name = "Noah"

# age = 5

# name = "Gussi"

# new_age = 10

# score = 0
# print(score)

# score = 10
# print(score)

# score = score + 5
# print(score)

# name = "Sheri"

# apple = "Red Delicious"
# print(apple)

# if apple == "Granny Smith":
#     print("The apple is green.")
# else:
#     print("The apple is not green.")


# '''
# Learn to code with Python is fun!
# '''

# name = "Alice"

# age = 28

# name = "Bob"

# total = 100 - 70

# name = 'Ahw'

# strings = f"Hi there, my name is {name} and I am {age} years old."

first_name = "Noah"
len(first_name)
print(len(first_name))  # prints the length of the string
# Beginner way:
print(0)
print(1)
print(2)
print(3)
print(4)

# Intermediate/beginner for loop:
for num in range(5):
    print(num)

# "Expert" single-line way using list comprehension:
[print(i) for i in range(5)]

# Demonstrating how Python functions take different kinds of parameters

# 1. Positional arguments (elementary way)
def greet_person(name, age):
    print(f"Hello {name}! You are {age} years old.")

# Usage with positional arguments:
greet_person("Alice", 30)  # 'Alice' is name, 30 is age

# 2. Keyword (named/explicit) arguments:
greet_person(age=25, name="Bob")  # Order doesn't matter when using keywords

# 3. Default parameters
def greet_city(name, city="Paris"):
    print(f"Hello {name} from {city}!")

greet_city("Charlie")           # city defaults to 'Paris'
greet_city("Dana", city="Rome") # city is set to 'Rome'

# 4. Variable-length positional arguments (*args)
def print_numbers(*args):
    print("Numbers passed in:", args)
    for n in args:
        print(n)

print_numbers(1, 2, 3)   # Pass as many arguments as you like!

# 5. Variable-length keyword arguments (**kwargs)
def print_info(**kwargs):
    print("Info passed in:", kwargs)
    for key, value in kwargs.items():
        print(f"{key} = {value}")

print_info(name="Eve", age=22, city="Berlin")

# 6. Combining all kinds (advanced)
def demo(a, b=2, *args, **kwargs):
    print("a =", a)
    print("b =", b)
    print("*args =", args)
    print("**kwargs =", kwargs)

# Only required argument
demo(10)
# With positional, defaults, *args and **kwarg
demo(1, 3, 4, 5, 6, country="USA", hobby="Music")
demo(10, 20, x=1, y=2)
demo(a=10, b=20, x=1, y=2)



# Explanation:
# - Parameters before *=* are positional or keyword (can be passed either way)
# - Parameters with *=* get default values if not provided
# - *args collects extra positional arguments as a tuple
# - **kwargs collects extra named arguments as a dict

a = []
b = []
# To use f-strings for descriptive output, format as follows:
print(f"a is b: {a is b}")
print(f"a == b: {a == b}")
print(f"a is not b: {a is not b}")
print(f"a != b: {a != b}")

# Create a list (mutable)
my_list = [1, 2, 3]
print("Original list:", my_list)  # [1, 2, 3]
print("Original ID:", id(my_list))  # Some number, e.g., 140000000000000

# Modify in-place: add, remove, change order
my_list.append(4)  # Add item
my_list.remove(2)  # Remove item
my_list.reverse()  # Change order
print("Modified list:", my_list)  # [4, 3, 1]  (or similar, depending on operations)
print("ID after changes:", id(my_list))  # SAME ID as before!

# Dict example (similar)
my_dict = {'a': 1, 'b': 2}
print("Original dict:", my_dict)  # {'a': 1, 'b': 2}
print("Original ID:", id(my_dict))

my_dict['c'] = 3  # Add
del my_dict['a']  # Remove
my_dict['b'] = 99  # Change value
print("Modified dict:", my_dict)  # {'b': 99, 'c': 3}
print("ID after changes:", id(my_dict))  # Still the same!

# Int (immutable)
num = 5
print("Original num:", num)  # 5
print("Original ID:", id(num))

num = num + 1  # Looks like "changing", but actually creates a new int
print("New num:", num)  # 6
print("New ID:", id(num))  # DIFFERENT ID!

# Str (immutable) — common gotcha
text = "hello"
print("Original text:", text)  # hello
print("Original ID:", id(text))

text = text.upper()  # Doesn't modify — returns a NEW string
print("New text:", text)  # HELLO
print("New ID:", id(text))  # Different ID

# You can't do text[0] = 'H' — that would error (strings are immutable)


"""
Weather API Client - Educational Example
=========================================

This module demonstrates Object-Oriented Programming (OOP) concepts applied to 
a weather API client. We'll show three progressive versions:

1. Basic OOP approach (simple class)
2. Intermediate OOP (with dataclasses for type safety)
3. Modern approach (with Protocol/ABC for extensibility)

Each version builds on concepts from the previous one.
"""

import requests
import json
from typing import Optional, Dict, Any
from dataclasses import dataclass
from abc import ABC, abstractmethod


# =============================================================================
# VERSION 1: BASIC OOP APPROACH
# =============================================================================
# WHY OOP IS BETTER:
# 1. Encapsulation: Related data (API URL, timeout) and behavior are grouped
# 2. Reusability: Create multiple instances with different configurations
# 3. State Management: Each instance maintains its own configuration
# 4. Single Responsibility: Class handles ONLY weather API operations
# =============================================================================

class WeatherClient:
    """
    A client for fetching weather data from the Open-Meteo API.
    
    This class encapsulates all weather API operations, making the code
    more organized, testable, and reusable.
    
    Attributes:
        base_url (str): The API endpoint URL
        timeout (int): Request timeout in seconds
    """
    
    def __init__(self, timeout: int = 10):
        """
        Initialize the weather client.
        
        Args:
            timeout: Maximum seconds to wait for API response (default: 10)
        
        WHY: Constructor centralizes configuration. You can create different
        instances with different timeouts without changing the code.
        """
        # Instance variables - each WeatherClient object has its own copy
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.timeout = timeout
    
    def get_temperature(self, latitude: float, longitude: float) -> Optional[float]:
        """
        Fetch the current temperature for given coordinates.
        
        Args:
            latitude: Geographic latitude (-90 to 90)
            longitude: Geographic longitude (-180 to 180)
        
        Returns:
            Temperature in Celsius, or None if request fails
        
        WHY METHOD: This is behavior associated with WeatherClient.
        Methods operate on instance data (self.base_url, self.timeout).
        """
        # Build URL using instance variable (self.base_url)
        url = f"{self.base_url}?latitude={latitude}&longitude={longitude}&current_weather=true"
        
        try:
            # Use instance variable for timeout (self.timeout)
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()  # Raise exception for 4xx/5xx status codes
            
            # Parse JSON response
            data = response.json()
            
            # Navigate nested dictionary structure safely
            if "current_weather" in data and "temperature" in data["current_weather"]:
                return data["current_weather"]["temperature"]
            else:
                print(f"Warning: Temperature data missing for ({latitude}, {longitude})")
                return None
                
        except requests.exceptions.Timeout:
            print(f"Error: Request timed out after {self.timeout} seconds")
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data: {e}")
            return None
    
    def get_full_weather_data(self, latitude: float, longitude: float) -> Optional[Dict[str, Any]]:
        """
        Fetch complete current weather data for given coordinates.
        
        Args:
            latitude: Geographic latitude
            longitude: Geographic longitude
        
        Returns:
            Dictionary with all weather data, or None if request fails
        
        WHY SEPARATE METHOD: Single Responsibility Principle - different methods
        for different use cases (just temperature vs. full data).
        """
        url = f"{self.base_url}?latitude={latitude}&longitude={longitude}&current_weather=true"
        
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            return data.get("current_weather")
            
        except requests.exceptions.RequestException as e:
            print(f"Error: {e}")
            return None


# =============================================================================
# VERSION 2: INTERMEDIATE OOP WITH DATACLASSES
# =============================================================================
# WHY DATACLASSES:
# 1. Type Safety: Define expected data structure explicitly
# 2. Validation: Catch errors early with type hints
# 3. Immutability: Use frozen=True to prevent accidental changes
# 4. Auto-generated methods: __init__, __repr__, __eq__ for free
# =============================================================================

@dataclass(frozen=True)  # frozen=True makes the object immutable (can't change after creation)
class Coordinates:
    """
    Represents geographic coordinates.
    
    WHY DATACLASS: Instead of passing two separate float values everywhere,
    we bundle them into one meaningful object. This makes the code more readable
    and prevents mistakes (e.g., swapping latitude and longitude).
    """
    latitude: float
    longitude: float
    
    def __post_init__(self):
        """
        Validate coordinates after initialization.
        
        WHY: Fail fast - catch invalid data immediately rather than when
        making API calls. This is called automatically after __init__.
        """
        if not -90 <= self.latitude <= 90:
            raise ValueError(f"Latitude must be between -90 and 90, got {self.latitude}")
        if not -180 <= self.longitude <= 180:
            raise ValueError(f"Longitude must be between -180 and 180, got {self.longitude}")


@dataclass(frozen=True)
class WeatherData:
    """
    Represents weather information for a location.
    
    WHY DATACLASS: Type-safe container for weather data. Instead of dict with
    string keys (error-prone), we have a proper object with attributes.
    The IDE can autocomplete fields, and you get clear error messages.
    """
    temperature: float
    windspeed: float
    wind_direction: float
    weather_code: int
    time: str
    location: Coordinates
    
    def __str__(self) -> str:
        """
        Human-readable string representation.
        
        WHY: Makes printing weather data nice and formatted automatically.
        """
        return (f"Weather at ({self.location.latitude}, {self.location.longitude}): "
                f"{self.temperature}°C, Wind: {self.windspeed} km/h")


class ImprovedWeatherClient:
    """
    Enhanced weather client using dataclasses for type safety.
    
    WHY IMPROVEMENT: 
    - Methods accept/return dataclass objects instead of primitives
    - Type hints everywhere for better IDE support
    - More explicit about what data we're working with
    """
    
    def __init__(self, timeout: int = 10):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.timeout = timeout
    
    def get_weather(self, coords: Coordinates) -> Optional[WeatherData]:
        """
        Fetch weather data for given coordinates.
        
        Args:
            coords: Coordinates object (not two separate floats!)
        
        Returns:
            WeatherData object or None
        
        WHY BETTER: Single parameter instead of two. Can't accidentally swap
        latitude and longitude. Type checker ensures we pass Coordinates object.
        """
        url = f"{self.base_url}?latitude={coords.latitude}&longitude={coords.longitude}&current_weather=true"
        
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            weather_raw = data.get("current_weather")
            if not weather_raw:
                return None
            
            # Convert raw dictionary to type-safe WeatherData object
            return WeatherData(
                temperature=weather_raw["temperature"],
                windspeed=weather_raw["windspeed"],
                wind_direction=weather_raw["winddirection"],
                weather_code=weather_raw["weathercode"],
                time=weather_raw["time"],
                location=coords
            )
            
        except (requests.exceptions.RequestException, KeyError) as e:
            print(f"Error: {e}")
            return None


# =============================================================================
# VERSION 3: MODERN APPROACH WITH ABSTRACT BASE CLASSES
# =============================================================================
# WHY ABC (Abstract Base Class):
# 1. Interface Definition: Define what ALL weather clients must implement
# 2. Extensibility: Easy to add new weather APIs (different providers)
# 3. Polymorphism: Code can work with any WeatherProvider implementation
# 4. Contract Enforcement: Python ensures all methods are implemented
# =============================================================================

class WeatherProvider(ABC):
    """
    Abstract base class defining the interface for weather data providers.
    
    WHY ABC: This is a CONTRACT. Any class that inherits from WeatherProvider
    MUST implement get_weather(). This enables polymorphism - we can swap
    different weather providers without changing code that uses them.
    
    Think of it like a USB interface - any device that implements USB can
    plug into a USB port. Similarly, any provider that implements this
    interface can be used by code expecting a WeatherProvider.
    """
    
    @abstractmethod
    def get_weather(self, coords: Coordinates) -> Optional[WeatherData]:
        """
        Fetch weather data. Must be implemented by subclasses.
        
        WHY ABSTRACT: Forces all implementations to have this method.
        You can't create a WeatherProvider without implementing get_weather.
        """
        pass


class OpenMeteoProvider(WeatherProvider):
    """
    Weather provider implementation for Open-Meteo API.
    
    WHY INHERITANCE: This IS-A WeatherProvider. It fulfills the contract
    by implementing get_weather(). We could add WeatherAPIProvider,
    VisualCrossingProvider, etc., all implementing the same interface.
    """
    
    def __init__(self, timeout: int = 10):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.timeout = timeout
    
    def get_weather(self, coords: Coordinates) -> Optional[WeatherData]:
        """Implementation of abstract method for Open-Meteo API."""
        url = f"{self.base_url}?latitude={coords.latitude}&longitude={coords.longitude}&current_weather=true"
        
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            
            weather_raw = data.get("current_weather")
            if not weather_raw:
                return None
            
            return WeatherData(
                temperature=weather_raw["temperature"],
                windspeed=weather_raw["windspeed"],
                wind_direction=weather_raw["winddirection"],
                weather_code=weather_raw["weathercode"],
                time=weather_raw["time"],
                location=coords
            )
            
        except (requests.exceptions.RequestException, KeyError) as e:
            print(f"Error: {e}")
            return None


class WeatherService:
    """
    High-level service for weather operations.
    
    WHY SERVICE LAYER: Separates business logic from API calls.
    This class orchestrates multiple operations and can work with
    ANY WeatherProvider implementation (dependency injection).
    """
    
    def __init__(self, provider: WeatherProvider):
        """
        Initialize with a weather provider.
        
        Args:
            provider: Any object implementing WeatherProvider interface
        
        WHY DEPENDENCY INJECTION: We pass in the provider rather than
        creating it here. This makes testing easy (inject mock provider)
        and allows swapping providers without changing this code.
        """
        self.provider = provider
    
    def compare_temperatures(self, locations: Dict[str, Coordinates]) -> Dict[str, Optional[float]]:
        """
        Fetch and compare temperatures for multiple locations.
        
        Args:
            locations: Dictionary mapping location names to coordinates
        
        Returns:
            Dictionary mapping location names to temperatures
        
        WHY: Business logic method that uses the provider. Demonstrates
        how high-level code can work with any provider implementation.
        """
        results = {}
        for name, coords in locations.items():
            weather = self.provider.get_weather(coords)
            results[name] = weather.temperature if weather else None
        return results


# =============================================================================
# DEMONSTRATION CODE
# =============================================================================

def demo_basic_oop():
    """Demonstrate Version 1: Basic OOP approach."""
    print("\n" + "="*60)
    print("VERSION 1: BASIC OOP APPROACH")
    print("="*60)
    
    # Create a weather client instance
    # WHY: Object creation - one instance, reusable for multiple calls
    client = WeatherClient(timeout=10)
    
    # Fetch temperature for Paris
    paris_temp = client.get_temperature(48.85, 2.35)
    if paris_temp:
        print(f"Paris temperature: {paris_temp}°C")
    
    # Fetch for multiple cities - reusing the same client
    cities = [
        ("London", 51.50, -0.12),
        ("Tokyo", 35.68, 139.69),
        ("Hong Kong", 22.28, 114.16)
    ]
    
    for name, lat, lon in cities:
        temp = client.get_temperature(lat, lon)
        if temp:
            print(f"{name} temperature: {temp}°C")


def demo_dataclasses():
    """Demonstrate Version 2: OOP with dataclasses."""
    print("\n" + "="*60)
    print("VERSION 2: OOP WITH DATACLASSES (TYPE SAFETY)")
    print("="*60)
    
    # Create type-safe coordinate objects
    # WHY: Cannot accidentally swap lat/long, validation happens immediately
    paris = Coordinates(latitude=48.85, longitude=2.35)
    london = Coordinates(latitude=51.50, longitude=-0.12)
    
    # Create client and fetch weather
    client = ImprovedWeatherClient(timeout=10)
    
    paris_weather = client.get_weather(paris)
    if paris_weather:
        print(paris_weather)  # Uses __str__ method for nice formatting
        print(f"  Wind direction: {paris_weather.wind_direction}°")
    
    london_weather = client.get_weather(london)
    if london_weather:
        print(london_weather)


def demo_modern_approach():
    """Demonstrate Version 3: Modern approach with ABC and dependency injection."""
    print("\n" + "="*60)
    print("VERSION 3: MODERN APPROACH (POLYMORPHISM & DI)")
    print("="*60)
    
    # Define locations
    locations = {
        "Paris": Coordinates(48.85, 2.35),
        "London": Coordinates(51.50, -0.12),
        "Tokyo": Coordinates(35.68, 139.69),
        "Hong Kong": Coordinates(22.28, 114.16)
    }
    
    # Create provider and inject it into service
    # WHY: Could swap OpenMeteoProvider for any other WeatherProvider
    provider = OpenMeteoProvider(timeout=10)
    service = WeatherService(provider)
    
    # Use high-level service method
    temperatures = service.compare_temperatures(locations)
    
    print("\nTemperature Comparison:")
    for city, temp in temperatures.items():
        if temp is not None:
            print(f"  {city}: {temp}°C")


# =============================================================================
# MAIN EXECUTION
# =============================================================================

if __name__ == "__main__":
    """
    Main entry point demonstrating all three approaches.
    
    WHY: Shows progression from basic OOP to modern Python patterns.
    Each version builds on concepts from the previous one.
    """
    
    print("\n🌤️  WEATHER API CLIENT - OOP EDUCATIONAL DEMO 🌤️")
    print("\nThis demo shows three progressive approaches to building a weather client:")
    print("1. Basic OOP: Simple class with methods")
    print("2. Dataclasses: Type-safe data containers")
    print("3. Modern: Abstract base classes and dependency injection")
    
    try:
        demo_basic_oop()
        demo_dataclasses()
        demo_modern_approach()
        
        print("\n" + "="*60)
        print("✅ All demonstrations completed successfully!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error during demonstration: {e}")
        import traceback
        traceback.print_exc()

"""
A Modern OOP-based Weather Query Script