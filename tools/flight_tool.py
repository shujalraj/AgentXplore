import requests
import os
from typing import Dict, Any, List
import json
from datetime import datetime, timedelta

class FlightTool:
    """Tool for searching and booking flights"""
    
    def __init__(self):
        self.api_key = os.getenv("FLIGHT_API_KEY")
        self.base_url = os.getenv("FLIGHT_API_URL", "https://api.flightsearch.com")
        
    def run(self, search_params: str) -> str:
        """
        Search for flights based on parameters
        
        Args:
            search_params (str): JSON string containing search parameters
            
        Returns:
            str: Formatted flight search results
        """
        try:
            if not self.api_key:
                return "Flight API key not configured. Please set FLIGHT_API_KEY environment variable."
            
            # Parse search parameters
            try:
                params = json.loads(search_params) if isinstance(search_params, str) else search_params
            except json.JSONDecodeError:
                return "Invalid search parameters format. Please provide valid JSON."
            
            # Validate required parameters
            required_fields = ["origin", "destination", "departure_date"]
            missing_fields = [field for field in required_fields if field not in params]
            
            if missing_fields:
                return f"Missing required fields: {', '.join(missing_fields)}"
            
            # Search for flights
            flights = self._search_flights(params)
            if not flights:
                return f"No flights found for {params['origin']} to {params['destination']} on {params['departure_date']}"
            
            # Format the response
            return self._format_flight_results(flights, params)
            
        except Exception as e:
            return f"Error searching for flights: {str(e)}"
    
    def _search_flights(self, params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Search for flights using the flight API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # Prepare search payload
            payload = {
                "origin": params["origin"],
                "destination": params["destination"],
                "departure_date": params["departure_date"],
                "return_date": params.get("return_date"),
                "adults": params.get("adults", 1),
                "cabin_class": params.get("cabin_class", "economy"),
                "max_results": params.get("max_results", 10)
            }
            
            # Make API call
            response = requests.post(
                f"{self.base_url}/search",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("flights", [])
            else:
                print(f"Flight API error: {response.status_code}")
                return []
                
        except requests.exceptions.RequestException as e:
            print(f"Network error: {str(e)}")
            return []
        except Exception as e:
            print(f"Error in flight search: {str(e)}")
            return []
    
    def _format_flight_results(self, flights: List[Dict[str, Any]], search_params: Dict[str, Any]) -> str:
        """Format flight results into a readable string"""
        try:
            if not flights:
                return "No flights found."
            
            formatted_results = [f"✈️ Flights from {search_params['origin']} to {search_params['destination']}:"]
            
            for i, flight in enumerate(flights[:5], 1):
                airline = flight.get("airline", "Unknown")
                flight_number = flight.get("flight_number", "N/A")
                departure_time = flight.get("departure_time", "N/A")
                arrival_time = flight.get("arrival_time", "N/A")
                duration = flight.get("duration", "N/A")
                price = flight.get("price", "N/A")
                cabin_class = flight.get("cabin_class", "Economy")
                
                formatted_results.append(f"""
{i}. {airline} {flight_number}
   Departure: {departure_time}
   Arrival: {arrival_time}
   Duration: {duration}
   Price: ${price}
   Class: {cabin_class}
                """.strip())
            
            return "\n".join(formatted_results)
            
        except Exception as e:
            return f"Error formatting flight results: {str(e)}"
    
    def get_airports(self, query: str) -> str:
        """Search for airports by name or code"""
        try:
            if not self.api_key:
                return "Flight API key not configured."
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.get(
                f"{self.base_url}/airports",
                headers=headers,
                params={"q": query},
                timeout=30
            )
            
            if response.status_code == 200:
                airports = response.json().get("airports", [])
                if airports:
                    formatted_airports = []
                    for airport in airports[:5]:
                        code = airport.get("code", "N/A")
                        name = airport.get("name", "N/A")
                        city = airport.get("city", "N/A")
                        formatted_airports.append(f"{code} - {name}, {city}")
                    
                    return "Airports found:\n" + "\n".join(formatted_airports)
                else:
                    return f"No airports found for '{query}'"
            else:
                return f"Error searching airports: {response.status_code}"
                
        except Exception as e:
            return f"Error searching airports: {str(e)}"
    
    def book_flight(self, flight_id: str, passenger_details: Dict[str, Any]) -> str:
        """Book a specific flight"""
        try:
            if not self.api_key:
                return "Flight API key not configured."
            
            # This would implement actual flight booking
            # For now, return a placeholder
            return f"Flight booking for {flight_id} - Feature coming soon! Please contact support for actual bookings."
            
        except Exception as e:
            return f"Error booking flight: {str(e)}"
