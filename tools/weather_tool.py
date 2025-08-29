import requests
import os
from typing import Dict, Any
import json

class WeatherTool:
    """Tool for getting weather information"""
    
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        self.base_url = "https://api.openweathermap.org/data/2.5"
        
    def run(self, location: str) -> str:
        """
        Get current weather information for a location
        
        Args:
            location (str): City name or coordinates (lat,lon)
            
        Returns:
            str: Formatted weather information
        """
        try:
            if not self.api_key:
                return "OpenWeather API key not configured. Please set OPENWEATHER_API_KEY environment variable."
            
            # Get current weather
            weather_data = self._get_current_weather(location)
            if not weather_data:
                return f"Could not retrieve weather data for {location}"
            
            # Format the response
            return self._format_weather_response(weather_data, location)
            
        except Exception as e:
            return f"Error getting weather information: {str(e)}"
    
    def _get_current_weather(self, location: str) -> Dict[str, Any]:
        """Get current weather data from OpenWeather API"""
        try:
            # Check if location is coordinates
            if ',' in location:
                lat, lon = location.split(',')
                url = f"{self.base_url}/weather"
                params = {
                    "lat": lat.strip(),
                    "lon": lon.strip(),
                    "appid": self.api_key,
                    "units": "metric"
                }
            else:
                url = f"{self.base_url}/weather"
                params = {
                    "q": location,
                    "appid": self.api_key,
                    "units": "metric"
                }
            
            response = requests.get(url, params=params, timeout=30)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Weather API error: {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"Network error: {str(e)}")
            return None
        except Exception as e:
            print(f"Error in weather API call: {str(e)}")
            return None
    
    def _format_weather_response(self, data: Dict[str, Any], location: str) -> str:
        """Format weather data into a readable string"""
        try:
            if not data or "main" not in data:
                return f"No weather data available for {location}"
            
            main = data["main"]
            weather = data["weather"][0] if data["weather"] else {}
            wind = data.get("wind", {})
            
            # Temperature conversion
            temp_c = main.get("temp", "N/A")
            feels_like = main.get("feels_like", "N/A")
            
            # Weather description
            description = weather.get("description", "Unknown").title()
            
            # Wind information
            wind_speed = wind.get("speed", "N/A")
            wind_direction = wind.get("deg", "N/A")
            
            # Humidity and pressure
            humidity = main.get("humidity", "N/A")
            pressure = main.get("pressure", "N/A")
            
            formatted_response = f"""
🌤️ Weather in {location}:
   Temperature: {temp_c}°C
   Feels like: {feels_like}°C
   Condition: {description}
   Humidity: {humidity}%
   Pressure: {pressure} hPa
   Wind: {wind_speed} m/s at {wind_direction}°
            """.strip()
            
            return formatted_response
            
        except Exception as e:
            return f"Error formatting weather response: {str(e)}"
    
    def get_forecast(self, location: str, days: int = 5) -> str:
        """Get weather forecast for a location"""
        try:
            if not self.api_key:
                return "OpenWeather API key not configured."
            
            # This would implement 5-day forecast
            # For now, return a placeholder
            return f"Weather forecast for {location} (next {days} days) - Feature coming soon!"
            
        except Exception as e:
            return f"Error getting forecast: {str(e)}"
