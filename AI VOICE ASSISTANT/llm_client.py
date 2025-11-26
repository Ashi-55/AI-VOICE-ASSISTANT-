import openai
from typing import Dict, List, Optional
from config import Config, logger
import json

class LLMClient:
    """Handles interactions with the OpenAI API."""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = Config.OPENAI_MODEL
        self.conversation_history: List[Dict[str, str]] = []
        
        # System prompt to guide the AI's behavior
        self.system_prompt = """
        You are JARVIS, an advanced AI assistant. Your responses should be concise, 
        helpful, and natural. Format your responses for speech output.
        """
        self._add_system_message(self.system_prompt)
    
    def _add_system_message(self, content: str):
        """Add a system message to the conversation history."""
        self.conversation_history.append({"role": "system", "content": content})
    
    def add_user_message(self, content: str):
        """Add a user message to the conversation history."""
        self.conversation_history.append({"role": "user", "content": content})
    
    def get_response(self, user_input: str) -> str:
        """Get a response from the LLM for the given user input."""
        try:
            self.add_user_message(user_input)
            
            # Keep conversation history to a reasonable length
            if len(self.conversation_history) > 10:  # Keep last 5 exchanges
                self.conversation_history = [self.conversation_history[0]] + self.conversation_history[-9:]
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
                max_tokens=150
            )
            
            assistant_message = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message.strip()
            
        except Exception as e:
            logger.error(f"Error getting response from LLM: {e}")
            return "I'm sorry, I encountered an error processing your request."
    
    def clear_conversation(self):
        """Clear the conversation history while keeping the system prompt."""
        self.conversation_history = [{"role": "system", "content": self.system_prompt}]
