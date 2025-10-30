"""Configuration module for the chatbot backend."""
import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Groq Configuration
    groq_api_key: str
    groq_model: str = "llama-3.3-70b-versatile"
    groq_api_url: Optional[str] = None
    request_timeout_seconds: Optional[int] = 30
    
    # Tavily Search API Configuration
    tavily_api_key: Optional[str] = None
    
    # Other settings
    mongo_uri: Optional[str] = None
    admin_key: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "ignore"  # Ignore extra fields in .env


settings = Settings()
