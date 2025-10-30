"""LangChain-enabled Groq client with theme filtering capabilities."""
from groq import Groq
from app.config import settings
from typing import List, Dict
import logging
import os

logger = logging.getLogger(__name__)


class LangChainGroqClient:
    """LangChain-enabled wrapper for Groq API interactions."""
    
    def __init__(self):
        """Initialize the Groq client."""
        try:
            # Initialize the Groq client
            self.client = Groq(api_key=settings.groq_api_key)
            self.model = settings.groq_model
            logger.info(f"Groq client initialized with model: {settings.groq_model}")
            
        except Exception as e:
            logger.error(f"Failed to initialize Groq client: {e}")
            raise
    
    def chat_completion_with_history(self, messages: List[Dict[str, str]], system_prompt: str = "") -> str:
        """
        Send messages to Groq with conversation history and system prompt.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            system_prompt: Optional system prompt for theme enforcement
            
        Returns:
            The assistant's response text
        """
        try:
            # Build message array for Groq API
            groq_messages = []
            
            # Add system message if provided
            if system_prompt:
                groq_messages.append({"role": "system", "content": system_prompt})
            
            # Add conversation history
            for msg in messages:
                groq_messages.append({"role": msg["role"], "content": msg["content"]})
            
            # Call Groq API
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=groq_messages,
                temperature=0.7,
                max_tokens=1024,
            )
            
            return completion.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Groq chat completion error: {e}")
            raise Exception(f"Groq API error: {str(e)}")
    
    def simple_chat_completion(self, user_message: str, system_prompt: str = "") -> str:
        """
        Simple chat completion for single message with optional system prompt.
        
        Args:
            user_message: The user's message
            system_prompt: Optional system prompt for theme enforcement
            
        Returns:
            The assistant's response text
        """
        try:
            messages = []
            
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            
            messages.append({"role": "user", "content": user_message})
            
            # Call Groq API
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
            )
            
            return completion.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Groq simple chat error: {e}")
            raise Exception(f"Groq API error: {str(e)}")
    
    def get_model_info(self) -> Dict[str, str]:
        """Get information about the current model."""
        return {
            "model": settings.groq_model,
            "provider": "Groq with LangChain-style Interface",
            "framework": "Custom LangChain-style Wrapper",
            "max_tokens": "1024",
            "temperature": "0.7"
        }


# Create global instance
langchain_groq_client = LangChainGroqClient()