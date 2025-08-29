#!/usr/bin/env python3
"""
Demo script for AgentXplore tools
Showcases the capabilities of each tool without requiring external API calls
"""

import os
import sys
import json
from unittest.mock import Mock, patch

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def demo_super_tool():
    """Demo the Super tool capabilities"""
    print("🔍 Super Tool Demo")
    print("=" * 40)
    
    try:
        from tools.super_tool import SuperTool
        
        # Mock the tool with test data
        with patch.dict(os.environ, {'SUPER_API_KEY': 'test_key'}):
            tool = SuperTool()
            
            # Mock API response
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {
                "results": [
                    {
                        "title": "AI Trends 2024",
                        "description": "Latest developments in artificial intelligence",
                        "url": "https://example.com/ai-trends"
                    },
                    {
                        "title": "Machine Learning Basics",
                        "description": "Introduction to machine learning concepts",
                        "url": "https://example.com/ml-basics"
                    }
                ]
            }
            
            with patch('requests.post', return_value=mock_response):
                result = tool.run("artificial intelligence trends")
                print("✅ Search Query: 'artificial intelligence trends'")
                print("📊 Results:")
                print(result)
                print()
                
    except Exception as e:
        print(f"❌ Super tool demo failed: {e}")

def demo_weather_tool():
    """Demo the Weather tool capabilities"""
    print("🌤️ Weather Tool Demo")
    print("=" * 40)
    
    try:
        from tools.weather_tool import WeatherTool
        
        # Mock the tool with test data
        with patch.dict(os.environ, {'OPENWEATHER_API_KEY': 'test_key'}):
            tool = WeatherTool()
            
            # Mock API response
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {
                "main": {
                    "temp": 22.5,
                    "feels_like": 24.0,
                    "humidity": 65,
                    "pressure": 1013
                },
                "weather": [{"description": "scattered clouds"}],
                "wind": {"speed": 3.2, "deg": 180}
            }
            
            with patch('requests.get', return_value=mock_response):
                result = tool.run("London")
                print("✅ Location: 'London'")
                print("📊 Weather Information:")
                print(result)
                print()
                
    except Exception as e:
        print(f"❌ Weather tool demo failed: {e}")

def demo_flight_tool():
    """Demo the Flight tool capabilities"""
    print("✈️ Flight Tool Demo")
    print("=" * 40)
    
    try:
        from tools.flight_tool import FlightTool
        
        # Mock the tool with test data
        with patch.dict(os.environ, {'FLIGHT_API_KEY': 'test_key'}):
            tool = FlightTool()
            
            # Mock API response
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {
                "flights": [
                    {
                        "airline": "British Airways",
                        "flight_number": "BA123",
                        "departure_time": "10:00 AM",
                        "arrival_time": "12:30 PM",
                        "duration": "2h 30m",
                        "price": 299,
                        "cabin_class": "Economy"
                    },
                    {
                        "airline": "Lufthansa",
                        "flight_number": "LH456",
                        "departure_time": "2:15 PM",
                        "arrival_time": "4:45 PM",
                        "duration": "2h 30m",
                        "price": 275,
                        "cabin_class": "Economy"
                    }
                ]
            }
            
            with patch('requests.post', return_value=mock_response):
                search_params = {
                    "origin": "JFK",
                    "destination": "LHR",
                    "departure_date": "2024-03-15",
                    "adults": 1,
                    "cabin_class": "economy"
                }
                
                result = tool.run(json.dumps(search_params))
                print("✅ Flight Search:")
                print(f"   From: {search_params['origin']}")
                print(f"   To: {search_params['destination']}")
                print(f"   Date: {search_params['departure_date']}")
                print("📊 Available Flights:")
                print(result)
                print()
                
    except Exception as e:
        print(f"❌ Flight tool demo failed: {e}")

def demo_whatsapp_integration():
    """Demo WhatsApp integration capabilities"""
    print("📱 WhatsApp Integration Demo")
    print("=" * 40)
    
    try:
        from whatsapp.whatsapp_handler import WhatsAppHandler
        
        # Mock the tool with test data
        with patch.dict(os.environ, {
            'WHATSAPP_ACCESS_TOKEN': 'test_token',
            'WHATSAPP_PHONE_NUMBER_ID': 'test_id',
            'WHATSAPP_VERIFY_TOKEN': 'test_verify'
        }):
            handler = WhatsAppHandler()
            
            print("✅ WhatsApp handler initialized")
            print("📋 Capabilities:")
            print("   • Receive messages via webhook")
            print("   • Process text and interactive messages")
            print("   • Send responses back to users")
            print("   • Support for template messages")
            print("   • Webhook signature verification")
            print()
            
    except Exception as e:
        print(f"❌ WhatsApp integration demo failed: {e}")

def demo_agent_capabilities():
    """Demo the AI agent capabilities"""
    print("🤖 AI Agent Demo")
    print("=" * 40)
    
    try:
        print("✅ LangChain Agent Features:")
        print("   • Natural language understanding")
        print("   • Tool selection and execution")
        print("   • Context-aware conversations")
        print("   • Multi-step reasoning")
        print("   • Integration with external APIs")
        print()
        print("🛠️ Available Tools:")
        print("   • Super Tool - Information search")
        print("   • Weather Tool - Weather data")
        print("   • Flight Tool - Flight search")
        print()
        print("💬 Example Conversations:")
        print("   User: 'What's the weather like in Paris?'")
        print("   Agent: Uses Weather Tool to get current conditions")
        print()
        print("   User: 'Find me a flight from NYC to London'")
        print("   Agent: Uses Flight Tool to search available flights")
        print()
        print("   User: 'Search for AI trends'")
        print("   Agent: Uses Super Tool to find relevant information")
        print()
        
    except Exception as e:
        print(f"❌ Agent capabilities demo failed: {e}")

def demo_api_endpoints():
    """Demo the available API endpoints"""
    print("🌐 API Endpoints Demo")
    print("=" * 40)
    
    try:
        print("✅ Available Endpoints:")
        print("   GET  /                    - Application status")
        print("   POST /chat                 - Chat with AI agent")
        print("   GET  /tools                - List available tools")
        print("   POST /tools/super          - Super search tool")
        print("   POST /tools/weather        - Weather information")
        print("   POST /tools/flight         - Flight search")
        print("   POST /whatsapp/webhook     - WhatsApp webhook")
        print()
        print("📝 Example API Usage:")
        print("   # Chat with agent")
        print("   curl -X POST http://localhost:5000/chat \\")
        print("     -H 'Content-Type: application/json' \\")
        print("     -d '{\"message\": \"Hello!\"}'")
        print()
        print("   # Get weather")
        print("   curl -X POST http://localhost:5000/tools/weather \\")
        print("     -H 'Content-Type: application/json' \\")
        print("     -d '{\"location\": \"Tokyo\"}'")
        print()
        
    except Exception as e:
        print(f"❌ API endpoints demo failed: {e}")

def main():
    """Run all demos"""
    print("🎉 Welcome to AgentXplore Demo!")
    print("=" * 60)
    print("This demo showcases the capabilities of each tool and component")
    print("without requiring external API calls or real credentials.")
    print()
    
    demos = [
        demo_super_tool,
        demo_weather_tool,
        demo_flight_tool,
        demo_whatsapp_integration,
        demo_agent_capabilities,
        demo_api_endpoints
    ]
    
    for demo in demos:
        try:
            demo()
            print("-" * 60)
        except Exception as e:
            print(f"❌ Demo {demo.__name__} failed: {e}")
            print("-" * 60)
    
    print("🎯 Demo completed!")
    print("\nTo run the actual application:")
    print("1. Copy config.env.example to .env")
    print("2. Configure your API keys in .env")
    print("3. Run: python start.py")
    print("\nTo test the application:")
    print("python test_app.py")

if __name__ == "__main__":
    main()
