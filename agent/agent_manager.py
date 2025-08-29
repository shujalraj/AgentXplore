from typing import Dict, Any, Optional
from langchain.agents import AgentExecutor
from langchain.schema import BaseMessage
import json

class AgentManager:
    """Manages the AI agent and coordinates with WhatsApp"""
    
    def __init__(self, agent_executor: AgentExecutor):
        self.agent = agent_executor
        self.conversation_history: Dict[str, list] = {}
        
    def process_message(self, user_id: str, message: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Process a user message through the AI agent
        
        Args:
            user_id (str): Unique identifier for the user
            message (str): The user's message
            context (Optional[Dict]): Additional context for the agent
            
        Returns:
            str: The agent's response
        """
        try:
            # Add message to conversation history
            self._add_to_history(user_id, "user", message)
            
            # Prepare context for the agent
            agent_context = self._prepare_context(user_id, context)
            
            # Run the agent
            response = self.agent.run(
                input=message,
                context=agent_context
            )
            
            # Add response to conversation history
            self._add_to_history(user_id, "assistant", response)
            
            return response
            
        except Exception as e:
            error_msg = f"I encountered an error processing your request: {str(e)}"
            self._add_to_history(user_id, "assistant", error_msg)
            return error_msg
    
    def _add_to_history(self, user_id: str, role: str, content: str) -> None:
        """Add a message to the conversation history"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({
            "role": role,
            "content": content,
            "timestamp": self._get_timestamp()
        })
        
        # Keep only last 10 messages to prevent memory issues
        if len(self.conversation_history[user_id]) > 10:
            self.conversation_history[user_id] = self.conversation_history[user_id][-10:]
    
    def _prepare_context(self, user_id: str, additional_context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Prepare context for the agent including conversation history"""
        context = {
            "user_id": user_id,
            "conversation_history": self.conversation_history.get(user_id, [])
        }
        
        if additional_context:
            context.update(additional_context)
        
        return context
    
    def _get_timestamp(self) -> str:
        """Get current timestamp as string"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_conversation_summary(self, user_id: str) -> str:
        """Get a summary of the conversation for a user"""
        if user_id not in self.conversation_history:
            return "No conversation history found."
        
        history = self.conversation_history[user_id]
        if not history:
            return "No conversation history found."
        
        summary = f"Conversation Summary for User {user_id}:\n"
        for i, msg in enumerate(history[-5:], 1):  # Last 5 messages
            role = msg["role"].title()
            content = msg["content"][:100] + "..." if len(msg["content"]) > 100 else msg["content"]
            summary += f"{i}. {role}: {content}\n"
        
        return summary
    
    def clear_conversation(self, user_id: str) -> bool:
        """Clear conversation history for a user"""
        try:
            if user_id in self.conversation_history:
                del self.conversation_history[user_id]
            return True
        except Exception:
            return False
    
    def get_agent_capabilities(self) -> Dict[str, Any]:
        """Get information about the agent's capabilities"""
        try:
            tools_info = []
            for tool in self.agent.tools:
                tools_info.append({
                    "name": tool.name,
                    "description": tool.description
                })
            
            return {
                "agent_type": "LangChain Agent",
                "available_tools": tools_info,
                "model": getattr(self.agent.llm, 'model_name', 'Unknown'),
                "capabilities": [
                    "Natural language processing",
                    "Tool usage",
                    "Context awareness",
                    "Conversation memory"
                ]
            }
        except Exception as e:
            return {"error": f"Could not retrieve agent capabilities: {str(e)}"}
