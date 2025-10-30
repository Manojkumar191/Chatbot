"""Groq API client wrapper."""
from groq import Groq
from app.config import settings
from typing import List, Dict


class GroqClient:
    """Wrapper for Groq API interactions."""
    
    def __init__(self):
        self.client = Groq(api_key=settings.groq_api_key)
        self.model = settings.groq_model
    
    def chat_completion(self, messages: List[Dict[str, str]]) -> str:
        """
        Send messages to Groq and return the response.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
        
        Returns:
            The assistant's response text
        """
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
            )
            return completion.choices[0].message.content
        except Exception as e:
            raise Exception(f"Groq API error: {str(e)}")


groq_client = GroqClient()
