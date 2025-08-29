#!/usr/bin/env python3
"""
Startup script for AgentXplore application
Checks environment variables and starts the Flask app
"""

import os
import sys
from dotenv import load_dotenv

def check_environment():
    """Check if required environment variables are set"""
    print("🔍 Checking environment configuration...")
    
    # Load environment variables
    load_dotenv()
    
    required_vars = [
        'OPENAI_API_KEY',
        'WHATSAPP_ACCESS_TOKEN',
        'WHATSAPP_PHONE_NUMBER_ID',
        'WHATSAPP_VERIFY_TOKEN'
    ]
    
    optional_vars = [
        'SUPER_API_KEY',
        'OPENWEATHER_API_KEY',
        'FLIGHT_API_KEY'
    ]
    
    missing_required = []
    missing_optional = []
    
    # Check required variables
    for var in required_vars:
        if not os.getenv(var):
            missing_required.append(var)
        else:
            print(f"✅ {var} is configured")
    
    # Check optional variables
    for var in optional_vars:
        if not os.getenv(var):
            missing_optional.append(var)
        else:
            print(f"✅ {var} is configured")
    
    # Report missing variables
    if missing_required:
        print(f"\n❌ Missing required environment variables:")
        for var in missing_required:
            print(f"   - {var}")
        print("\nPlease set these variables in your .env file")
        return False
    
    if missing_optional:
        print(f"\n⚠️  Missing optional environment variables:")
        for var in missing_optional:
            print(f"   - {var}")
        print("These are not required but enable additional functionality")
    
    print("\n✅ Environment check completed")
    return True

def check_dependencies():
    """Check if required Python packages are installed"""
    print("\n📦 Checking Python dependencies...")
    
    required_packages = [
        'flask',
        'langchain',
        'langchain_openai',
        'openai',
        'requests',
        'python-dotenv',
        'flask-cors',
        'twilio'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is not installed")
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please install them using: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed")
    return True

def start_application():
    """Start the Flask application"""
    print("\n🚀 Starting AgentXplore application...")
    
    try:
        # Import and start the app
        from app import app
        
        print("✅ Application imported successfully")
        print("🌐 Starting Flask development server...")
        print("📱 Application will be available at: http://localhost:5000")
        print("📱 WhatsApp webhook endpoint: http://localhost:5000/whatsapp/webhook")
        print("\n💡 Press Ctrl+C to stop the server")
        print("=" * 60)
        
        # Start the app
        app.run(
            debug=True,
            host='0.0.0.0',
            port=5000
        )
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please check that all files are in the correct locations")
        return False
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False

def main():
    """Main startup function"""
    print("🤖 Welcome to AgentXplore!")
    print("=" * 60)
    
    # Check environment
    if not check_environment():
        print("\n❌ Environment check failed. Please fix the issues above.")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Dependency check failed. Please install missing packages.")
        sys.exit(1)
    
    # Start application
    try:
        start_application()
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
