# AgentXplore

AgentXplore is an intelligent exploration and automation agent designed to discover, analyze, and interact with data, APIs, and workflows. It combines the power of AI-driven reasoning with modular connectors, enabling teams to automate tasks, extract insights, and explore complex systems with ease.

## 🚀 Features

- **AI-Powered Agent**: Built with LangChain for intelligent conversation and task execution
- **Multi-Tool Integration**: 
  - **Super Tool**: Search and retrieve information from Super API
  - **Weather Tool**: Get current weather information for any location
  - **Flight Tool**: Search and book flights with comprehensive options
- **WhatsApp Business Integration**: Users can interact directly through WhatsApp
- **Flask Web API**: RESTful API endpoints for all tools and agent interactions
- **Modular Architecture**: Easy to extend with new tools and capabilities

## 🛠️ Tech Stack

- **Backend**: Flask (Python web framework)
- **AI Framework**: LangChain with OpenAI integration
- **WhatsApp**: WhatsApp Business API integration
- **APIs**: Super API, OpenWeather API, Flight Search API
- **Architecture**: Modular tool-based system with agent orchestration

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- WhatsApp Business API credentials
- Super API key (optional)
- OpenWeather API key (optional)
- Flight Search API key (optional)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd AgentXplore
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Copy the example environment file and configure your API keys:

```bash
cp config.env.example .env
```

Edit `.env` with your actual API keys:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_actual_openai_api_key

# WhatsApp Business API Configuration
WHATSAPP_ACCESS_TOKEN=your_whatsapp_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_VERIFY_TOKEN=your_webhook_verify_token

# Other API keys as needed...
```

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🔧 API Endpoints

### Core Endpoints

- `GET /` - Application status and available endpoints
- `POST /chat` - Chat with the AI agent
- `GET /tools` - List available tools

### Tool Endpoints

- `POST /tools/super` - Use Super search tool
- `POST /tools/weather` - Get weather information
- `POST /tools/flight` - Search for flights

### WhatsApp Integration

- `POST /whatsapp/webhook` - WhatsApp webhook endpoint

## 💬 WhatsApp Integration

### Setup WhatsApp Business API

1. **Create Meta Developer Account**: Go to [Meta Developers](https://developers.facebook.com/)
2. **Create WhatsApp Business App**: Set up your WhatsApp Business application
3. **Configure Webhook**: Set the webhook URL to `https://yourdomain.com/whatsapp/webhook`
4. **Verify Token**: Use the verify token from your `.env` file

### WhatsApp Message Flow

1. User sends message to your WhatsApp Business number
2. WhatsApp sends webhook to your application
3. AI agent processes the message using available tools
4. Response is sent back to user via WhatsApp

## 🛠️ Tool Usage Examples

### Super Tool

```bash
curl -X POST http://localhost:5000/tools/super \
  -H "Content-Type: application/json" \
  -d '{"query": "artificial intelligence trends 2024"}'
```

### Weather Tool

```bash
curl -X POST http://localhost:5000/tools/weather \
  -H "Content-Type: application/json" \
  -d '{"location": "New York"}'
```

### Flight Tool

```bash
curl -X POST http://localhost:5000/tools/flight \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "JFK",
    "destination": "LAX",
    "departure_date": "2024-03-15",
    "adults": 1,
    "cabin_class": "economy"
  }'
```

### Chat with Agent

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the weather like in London and can you find me a flight there?"}'
```

## 🔌 Adding New Tools

To add a new tool:

1. **Create Tool Class**: Create a new file in `tools/` directory
2. **Implement Interface**: Follow the pattern of existing tools
3. **Register Tool**: Add the tool to the tools list in `app.py`
4. **Add Endpoint**: Create a new endpoint in `app.py` if needed

Example tool structure:

```python
class NewTool:
    def __init__(self):
        # Initialize tool configuration
        pass
    
    def run(self, input_data: str) -> str:
        # Implement tool logic
        return "Tool response"
```

## 🏗️ Project Structure

```
AgentXplore/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── config.env.example     # Environment configuration template
├── README.md             # This file
├── tools/                # Tool implementations
│   ├── __init__.py
│   ├── super_tool.py     # Super API integration
│   ├── weather_tool.py   # Weather API integration
│   └── flight_tool.py    # Flight search integration
├── whatsapp/             # WhatsApp integration
│   ├── __init__.py
│   └── whatsapp_handler.py
└── agent/                # Agent management
    ├── __init__.py
    └── agent_manager.py
```

## 🔒 Security Considerations

- **API Keys**: Never commit API keys to version control
- **Webhook Verification**: Always verify WhatsApp webhook signatures
- **Rate Limiting**: Implement rate limiting for production use
- **Input Validation**: Validate all user inputs
- **HTTPS**: Use HTTPS in production for webhook endpoints

## 🚀 Deployment

### Local Development

```bash
python app.py
```

### Production Deployment

1. **Environment Variables**: Set production environment variables
2. **WSGI Server**: Use Gunicorn or uWSGI
3. **Reverse Proxy**: Configure Nginx or Apache
4. **SSL Certificate**: Install SSL certificate for HTTPS
5. **Process Manager**: Use PM2 or systemd for process management

Example Gunicorn deployment:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🧪 Testing

### Manual Testing

1. **Start Application**: Run `python app.py`
2. **Test Endpoints**: Use curl or Postman to test API endpoints
3. **Test WhatsApp**: Send messages to your WhatsApp Business number

### Automated Testing

```bash
# Install testing dependencies
pip install pytest pytest-flask

# Run tests
pytest
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

- Create an issue in the GitHub repository
- Check the documentation
- Review the example configurations

## 🔮 Future Enhancements

- [ ] Voice message support
- [ ] Image processing capabilities
- [ ] Multi-language support
- [ ] Advanced conversation memory
- [ ] Tool chaining and workflows
- [ ] Analytics and usage tracking
- [ ] User authentication and management
- [ ] Plugin system for custom tools

---

**Built with ❤️ using LangChain, Flask, and WhatsApp Business API**
