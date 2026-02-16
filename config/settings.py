"""
Configuration settings for the Research Paper Assistant.
Manages API keys, model parameters, and application settings.
"""

import os
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Google Gemini API Configuration
    google_api_key: str = Field(
        default="",
        description="Google Gemini API key"
    )
    
    # Model Configuration
    model_name: str = Field(
        default="gemini-2.0-flash-exp",
        description="Gemini model to use"
    )
    
    temperature: float = Field(
        default=0.3,
        ge=0.0,
        le=1.0,
        description="Model temperature for response generation"
    )
    
    max_output_tokens: int = Field(
        default=8192,
        description="Maximum tokens in model output"
    )
    
    # Application Settings
    verbose: bool = Field(
        default=True,
        description="Enable verbose logging"
    )
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    def validate_api_key(self) -> bool:
        """Validate that API key is configured."""
        if not self.google_api_key or self.google_api_key == "your_gemini_api_key_here":
            return False
        return True


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get application settings instance."""
    return settings
