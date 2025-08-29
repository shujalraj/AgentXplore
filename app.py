from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import json
from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from langchain.tools import Tool
from tools.super_tool import SuperTool
from tools.weather_tool import WeatherTool
from tools.flight_tool import FlightTool
from whatsapp.whatsapp_handler import WhatsAppHandler
from agent.agent_manager import AgentManager

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize tools
super_tool = SuperTool()
weather_tool = WeatherTool()
flight_tool = FlightTool()

# Initialize LangChain agent
llm = ChatOpenAI(
    temperature=0,
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-3.5-turbo"
)

tools = [
    Tool(
        name="Super Tool",
        func=super_tool.run,
        description="Useful for searching and retrieving information from Super API"
    ),
    Tool(
        name="Weather Tool",
        func=weather_tool.run,
        description="Useful for getting current weather information for a specific location"
    ),
    Tool(
        name="Flight Tool",
        func=flight_tool.run,
        description="Useful for searching and booking flights"
    )
]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Initialize WhatsApp handler
whatsapp_handler = WhatsAppHandler()

@app.route('/')
def home():
    return jsonify({
        "message": "AgentXplore AI Agent API",
        "status": "running",
        "endpoints": {
            "chat": "/chat",
            "whatsapp_webhook": "/whatsapp/webhook",
            "tools": "/tools"
        }
    })

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({"error": "Message is required"}), 400
        
        # Process with LangChain agent
        response = agent.run(user_message)
        
        return jsonify({
            "response": response,
            "status": "success"
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/whatsapp/webhook', methods=['POST'])
def whatsapp_webhook():
    try:
        # Handle WhatsApp webhook
        response = whatsapp_handler.handle_webhook(request)
        return response
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/tools', methods=['GET'])
def list_tools():
    """List available tools and their descriptions"""
    tools_info = [
        {
            "name": "Super Tool",
            "description": "Search and retrieve information from Super API",
            "endpoint": "/tools/super"
        },
        {
            "name": "Weather Tool", 
            "description": "Get current weather information for locations",
            "endpoint": "/tools/weather"
        },
        {
            "name": "Flight Tool",
            "description": "Search and book flights",
            "endpoint": "/tools/flight"
        }
    ]
    
    return jsonify({
        "tools": tools_info,
        "status": "success"
    })

@app.route('/tools/super', methods=['POST'])
def super_endpoint():
    """Direct access to Super tool"""
    try:
        data = request.get_json()
        query = data.get('query', '')
        
        if not query:
            return jsonify({"error": "Query is required"}), 400
        
        result = super_tool.run(query)
        return jsonify({"result": result, "status": "success"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/tools/weather', methods=['POST'])
def weather_endpoint():
    """Direct access to Weather tool"""
    try:
        data = request.get_json()
        location = data.get('location', '')
        
        if not location:
            return jsonify({"error": "Location is required"}), 400
        
        result = weather_tool.run(location)
        return jsonify({"result": result, "status": "success"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/tools/flight', methods=['POST'])
def flight_endpoint():
    """Direct access to Flight tool"""
    try:
        data = request.get_json()
        search_params = data.get('search_params', {})
        
        if not search_params:
            return jsonify({"error": "Search parameters are required"}), 400
        
        result = flight_tool.run(json.dumps(search_params))
        return jsonify({"result": result, "status": "success"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
