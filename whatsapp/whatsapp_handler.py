import os
import json
import requests
from flask import request, jsonify
from typing import Dict, Any, Optional
import hmac
import hashlib
import base64

class WhatsAppHandler:
    """Handler for WhatsApp Business API integration"""
    
    def __init__(self):
        self.access_token = os.getenv("WHATSAPP_ACCESS_TOKEN")
        self.phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
        self.verify_token = os.getenv("WHATSAPP_VERIFY_TOKEN")
        self.api_version = os.getenv("WHATSAPP_API_VERSION", "v18.0")
        self.base_url = f"https://graph.facebook.com/{self.api_version}"
        
    def handle_webhook(self, flask_request) -> jsonify:
        """Handle incoming WhatsApp webhook"""
        try:
            # Handle webhook verification
            if flask_request.method == "GET":
                return self._handle_verification(flask_request)
            
            # Handle incoming messages
            elif flask_request.method == "POST":
                return self._handle_message(flask_request)
            
            else:
                return jsonify({"error": "Method not allowed"}), 405
                
        except Exception as e:
            print(f"Error handling WhatsApp webhook: {str(e)}")
            return jsonify({"error": "Internal server error"}), 500
    
    def _handle_verification(self, flask_request) -> jsonify:
        """Handle webhook verification from WhatsApp"""
        try:
            mode = flask_request.args.get("hub.mode")
            token = flask_request.args.get("hub.verify_token")
            challenge = flask_request.args.get("hub.challenge")
            
            if mode == "subscribe" and token == self.verify_token:
                print("Webhook verified successfully")
                return challenge
            else:
                print("Webhook verification failed")
                return jsonify({"error": "Verification failed"}), 403
                
        except Exception as e:
            print(f"Error in verification: {str(e)}")
            return jsonify({"error": "Verification error"}), 500
    
    def _handle_message(self, flask_request) -> jsonify:
        """Handle incoming WhatsApp messages"""
        try:
            # Verify webhook signature
            if not self._verify_signature(flask_request):
                return jsonify({"error": "Invalid signature"}), 401
            
            # Parse the webhook data
            webhook_data = flask_request.get_json()
            
            if not webhook_data:
                return jsonify({"error": "No data received"}), 400
            
            # Extract message data
            entry = webhook_data.get("entry", [])
            if not entry:
                return jsonify({"status": "ok"})
            
            # Process each entry
            for entry_item in entry:
                changes = entry_item.get("changes", [])
                for change in changes:
                    if change.get("value", {}).get("messages"):
                        messages = change["value"]["messages"]
                        for message in messages:
                            self._process_message(message)
            
            return jsonify({"status": "ok"})
            
        except Exception as e:
            print(f"Error processing message: {str(e)}")
            return jsonify({"error": "Message processing error"}), 500
    
    def _verify_signature(self, flask_request) -> bool:
        """Verify webhook signature from WhatsApp"""
        try:
            signature = flask_request.headers.get("X-Hub-Signature-256", "")
            if not signature or not signature.startswith("sha256="):
                return False
            
            # Get the raw body
            body = flask_request.get_data()
            
            # Calculate expected signature
            expected_signature = "sha256=" + hmac.new(
                self.verify_token.encode('utf-8'),
                body,
                hashlib.sha256
            ).hexdigest()
            
            return hmac.compare_digest(signature, expected_signature)
            
        except Exception as e:
            print(f"Error verifying signature: {str(e)}")
            return False
    
    def _process_message(self, message: Dict[str, Any]) -> None:
        """Process individual WhatsApp message"""
        try:
            message_type = message.get("type", "text")
            from_number = message.get("from")
            message_id = message.get("id")
            
            if message_type == "text":
                text_content = message.get("text", {}).get("body", "")
                self._handle_text_message(from_number, text_content, message_id)
            elif message_type == "interactive":
                self._handle_interactive_message(from_number, message, message_id)
            else:
                # Send unsupported message type response
                self.send_message(from_number, "I can only process text messages at the moment.")
                
        except Exception as e:
            print(f"Error processing individual message: {str(e)}")
    
    def _handle_text_message(self, from_number: str, text: str, message_id: str) -> None:
        """Handle text messages from WhatsApp"""
        try:
            print(f"Received message from {from_number}: {text}")
            
            # Here you would integrate with your LangChain agent
            # For now, send a simple response
            response = self._generate_response(text)
            self.send_message(from_number, response)
            
        except Exception as e:
            print(f"Error handling text message: {str(e)}")
            self.send_message(from_number, "Sorry, I encountered an error processing your message.")
    
    def _handle_interactive_message(self, from_number: str, message: Dict[str, Any], message_id: str) -> None:
        """Handle interactive messages (buttons, lists) from WhatsApp"""
        try:
            interactive = message.get("interactive", {})
            interactive_type = interactive.get("type")
            
            if interactive_type == "button_reply":
                button_text = interactive.get("button_reply", {}).get("title", "")
                self._handle_text_message(from_number, button_text, message_id)
            elif interactive_type == "list_reply":
                list_text = interactive.get("list_reply", {}).get("title", "")
                self._handle_text_message(from_number, list_text, message_id)
            else:
                self.send_message(from_number, "I received your interactive message but I'm not sure how to process it.")
                
        except Exception as e:
            print(f"Error handling interactive message: {str(e)}")
            self.send_message(from_number, "Sorry, I encountered an error processing your interactive message.")
    
    def _generate_response(self, user_message: str) -> str:
        """Generate response using the AI agent"""
        try:
            # This would integrate with your LangChain agent
            # For now, return a simple response
            if "weather" in user_message.lower():
                return "I can help you with weather information! Just tell me a city name."
            elif "flight" in user_message.lower():
                return "I can help you search for flights! Please provide origin, destination, and departure date."
            elif "search" in user_message.lower():
                return "I can help you search for information! What would you like to know?"
            else:
                return "Hello! I'm your AI assistant. I can help you with:\n• Weather information\n• Flight searches\n• General information searches\n\nWhat would you like to know?"
                
        except Exception as e:
            print(f"Error generating response: {str(e)}")
            return "I'm having trouble processing your request right now. Please try again later."
    
    def send_message(self, to_number: str, message_text: str) -> bool:
        """Send a message via WhatsApp Business API"""
        try:
            if not self.access_token or not self.phone_number_id:
                print("WhatsApp credentials not configured")
                return False
            
            url = f"{self.base_url}/{self.phone_number_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messaging_product": "whatsapp",
                "to": to_number,
                "type": "text",
                "text": {"body": message_text}
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                print(f"Message sent successfully to {to_number}")
                return True
            else:
                print(f"Failed to send message: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"Error sending WhatsApp message: {str(e)}")
            return False
    
    def send_template_message(self, to_number: str, template_name: str, language_code: str = "en_US", components: Optional[list] = None) -> bool:
        """Send a template message via WhatsApp Business API"""
        try:
            if not self.access_token or not self.phone_number_id:
                print("WhatsApp credentials not configured")
                return False
            
            url = f"{self.base_url}/{self.phone_number_id}/messages"
            
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messaging_product": "whatsapp",
                "to": to_number,
                "type": "template",
                "template": {
                    "name": template_name,
                    "language": {"code": language_code}
                }
            }
            
            if components:
                payload["template"]["components"] = components
            
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                print(f"Template message sent successfully to {to_number}")
                return True
            else:
                print(f"Failed to send template message: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"Error sending template message: {str(e)}")
            return False
