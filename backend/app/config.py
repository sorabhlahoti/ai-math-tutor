"""
Configuration management for the application.
Loads from .env file if present, otherwise uses safe defaults.

Why this file exists:
- Centralizes all configuration in one place
- Separates config from code (12-factor app principle)
- Provides safe defaults for development
- Makes testing and deployment easier
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
import os

class Settings(BaseSettings):
    """Application settings with safe defaults for development"""
    
    # Database - optional for initial setup
    DATABASE_URL: str = "sqlite:///./test.db"  # Safe default, works immediately
    
    # Clerk Auth - optional for initial setup
    CLERK_PEM_PUBLIC_KEY: str = ""
    
    # AI Services - optional for initial setup
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama2"
    
    # Supabase Storage - optional for initial setup
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""
    
    # CORS - allow local development by default
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
    ]
    
    # Environment
    ENVIRONMENT: str = "development"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"  # Ignore extra fields in .env
    )

# Create settings instance
# This will work even if .env doesn't exist
settings = Settings()

# Print loaded config (useful for debugging)

print("Current configuration:")
print(f"DATABASE_URL: {settings.DATABASE_URL}")
print(f"ENVIRONMENT: {settings.ENVIRONMENT}")
print(f"ALLOWED_ORIGINS: {settings.ALLOWED_ORIGINS}")