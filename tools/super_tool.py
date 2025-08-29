import requests
import os
from typing import Dict, Any
import json

class SuperTool:
    """Tool for interacting with Super API"""
    
    def __init__(self):
        self.api_key = os.getenv("SUPER_API_KEY")
        self.base_url = os.getenv("SUPER_API_URL", "https://api.super.com")
        
    def run(self, query: str) -> str:
        """
        Execute a search query using Super API
        
        Args:
            query (str): The search query to execute
            
        Returns:
            str: Formatted response from Super API
        """
        try:
            if not self.api_key:
                return "Super API key not configured. Please set SUPER_API_KEY environment variable."
            
            # Prepare the request
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "query": query,
                "max_results": 10
            }
            
            # Make the API call
            response = requests.post(
                f"{self.base_url}/search",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                return self._format_response(data)
            else:
                return f"Error: Super API returned status code {response.status_code}"
                
        except requests.exceptions.RequestException as e:
            return f"Network error: {str(e)}"
        except Exception as e:
            return f"Error processing Super API request: {str(e)}"
    
    def _format_response(self, data: Dict[str, Any]) -> str:
        """Format the API response into a readable string"""
        try:
            if "results" in data and data["results"]:
                formatted_results = []
                for i, result in enumerate(data["results"][:5], 1):
                    title = result.get("title", "No title")
                    description = result.get("description", "No description")
                    url = result.get("url", "No URL")
                    
                    formatted_results.append(
                        f"{i}. {title}\n   {description}\n   URL: {url}\n"
                    )
                
                return "Super API Results:\n" + "\n".join(formatted_results)
            else:
                return "No results found for your query."
                
        except Exception as e:
            return f"Error formatting response: {str(e)}"
    
    def get_api_info(self) -> str:
        """Get information about the Super API configuration"""
        return f"Super API configured with base URL: {self.base_url}"
