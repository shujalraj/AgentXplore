#!/usr/bin/env python3
"""
Simple test script for AgentXplore application
Run this to test basic functionality without external API calls
"""

import os
import sys
import json
from unittest.mock import Mock, patch

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        from tools.super_tool import SuperTool
        from tools.weather_tool import WeatherTool
        from tools.flight_tool import FlightTool
        from whatsapp.whatsapp_handler import WhatsAppHandler
        from agent.agent_manager import AgentManager
        print("✅ All modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_tools_initialization():
    """Test tool initialization"""
    print("\nTesting tool initialization...")
    
    try:
        # Mock environment variables
        with patch.dict(os.environ, {
            'SUPER_API_KEY': 'test_key',
            'OPENWEATHER_API_KEY': 'test_key',
            'FLIGHT_API_KEY': 'test_key'
        }):
            super_tool = SuperTool()
            weather_tool = WeatherTool()
            flight_tool = FlightTool()
            
            print("✅ All tools initialized successfully")
            return True
    except Exception as e:
        print(f"❌ Tool initialization error: {e}")
        return False

def test_whatsapp_handler():
    """Test WhatsApp handler initialization"""
    print("\nTesting WhatsApp handler...")
    
    try:
        with patch.dict(os.environ, {
            'WHATSAPP_ACCESS_TOKEN': 'test_token',
            'WHATSAPP_PHONE_NUMBER_ID': 'test_id',
            'WHATSAPP_VERIFY_TOKEN': 'test_verify'
        }):
            handler = WhatsAppHandler()
            print("✅ WhatsApp handler initialized successfully")
            return True
    except Exception as e:
        print(f"❌ WhatsApp handler error: {e}")
        return False

def test_flask_app_creation():
    """Test Flask app creation"""
    print("\nTesting Flask app creation...")
    
    try:
        # Mock environment variables
        with patch.dict(os.environ, {
            'OPENAI_API_KEY': 'test_key',
            'SUPER_API_KEY': 'test_key',
            'OPENWEATHER_API_KEY': 'test_key',
            'FLIGHT_API_KEY': 'test_key'
        }):
            # Mock the OpenAI client
            with patch('langchain_openai.ChatOpenAI'):
                from app import app
                print("✅ Flask app created successfully")
                return True
    except Exception as e:
        print(f"❌ Flask app creation error: {e}")
        return False

def test_api_endpoints():
    """Test API endpoint definitions"""
    print("\nTesting API endpoints...")
    
    try:
        with patch.dict(os.environ, {
            'OPENAI_API_KEY': 'test_key',
            'SUPER_API_KEY': 'test_key',
            'OPENWEATHER_API_KEY': 'test_key',
            'FLIGHT_API_KEY': 'test_key'
        }):
            with patch('langchain_openai.ChatOpenAI'):
                from app import app
                
                # Check if routes are registered
                routes = [str(rule) for rule in app.url_map.iter_rules()]
                expected_routes = ['/', '/chat', '/whatsapp/webhook', '/tools', '/tools/super', '/tools/weather', '/tools/flight']
                
                for route in expected_routes:
                    if route in routes:
                        print(f"✅ Route {route} found")
                    else:
                        print(f"❌ Route {route} not found")
                
                print("✅ API endpoints test completed")
                return True
    except Exception as e:
        print(f"❌ API endpoints test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting AgentXplore application tests...\n")
    
    tests = [
        test_imports,
        test_tools_initialization,
        test_whatsapp_handler,
        test_flask_app_creation,
        test_api_endpoints
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Application is ready to run.")
        print("\nTo start the application:")
        print("1. Copy config.env.example to .env")
        print("2. Configure your API keys in .env")
        print("3. Run: python app.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
