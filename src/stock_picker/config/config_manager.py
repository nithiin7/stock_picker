"""Configuration management for Stock Picker."""

import os
import logging
from typing import Optional, Dict, Any
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class PushNotificationConfig:
    """Configuration for push notifications."""
    user_key: Optional[str]
    app_token: Optional[str]
    enabled: bool = False

@dataclass
class MemoryConfig:
    """Configuration for memory storage."""
    path: str = "./memory"
    ltm_db_path: str = "./memory/long_term_memory_storage.db"

@dataclass
class OutputConfig:
    """Configuration for output storage."""
    path: str = "./output"

@dataclass
class CrewConfig:
    """Configuration for crew behavior."""
    max_companies: int = 3
    research_depth: str = "comprehensive"
    default_sector: str = "Technology"

class ConfigManager:
    """Manages configuration for the Stock Picker application."""
    
    def __init__(self):
        """Initialize the configuration manager."""
        self._load_environment()
    
    def _load_environment(self) -> None:
        """Load configuration from environment variables."""
        # OpenAI API
        self.openai_api_key = self._get_required_env("OPENAI_API_KEY")
        
        # Push notifications
        pushover_user = os.getenv("PUSHOVER_USER")
        pushover_token = os.getenv("PUSHOVER_TOKEN")
        self.push_notifications = PushNotificationConfig(
            user_key=pushover_user,
            app_token=pushover_token,
            enabled=bool(pushover_user and pushover_token)
        )
        
        # Logging
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.log_file = os.getenv("LOG_FILE", "stock_picker.log")
        
        # Memory
        memory_path = os.getenv("MEMORY_PATH", "./memory")
        self.memory = MemoryConfig(
            path=memory_path,
            ltm_db_path=os.path.join(memory_path, "long_term_memory_storage.db")
        )
        
        # Output
        output_path = os.getenv("OUTPUT_PATH", "./output")
        self.output = OutputConfig(path=output_path)
        
        # Crew
        self.crew = CrewConfig(
            max_companies=int(os.getenv("MAX_COMPANIES", "3")),
            research_depth=os.getenv("RESEARCH_DEPTH", "comprehensive"),
            default_sector=os.getenv("DEFAULT_SECTOR", "Technology")
        )
        
        logger.info("Configuration loaded successfully")
    
    def _get_required_env(self, key: str) -> str:
        """Get a required environment variable or raise an error."""
        value = os.getenv(key)
        if not value:
            raise ValueError(f"Required environment variable {key} is not set")
        return value
    
    def validate(self) -> bool:
        """Validate the configuration."""
        try:
            # Check OpenAI API key
            if not self.openai_api_key:
                logger.error("OpenAI API key is required")
                return False
            
            # Check directories
            os.makedirs(self.memory.path, exist_ok=True)
            os.makedirs(self.output.path, exist_ok=True)
            
            # Validate crew configuration
            if self.crew.max_companies < 1:
                logger.error("MAX_COMPANIES must be at least 1")
                return False
            
            valid_depths = ["basic", "comprehensive", "expert"]
            if self.crew.research_depth not in valid_depths:
                logger.error(f"RESEARCH_DEPTH must be one of: {valid_depths}")
                return False
            
            logger.info("Configuration validation passed")
            return True
            
        except Exception as e:
            logger.error(f"Configuration validation failed: {e}")
            return False
    
    def get_crew_inputs(self, sector: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """Get inputs for the crew execution."""
        inputs = {
            'sector': sector or self.crew.default_sector,
            'max_companies': self.crew.max_companies,
            'research_depth': self.crew.research_depth,
            'push_notifications_enabled': self.push_notifications.enabled
        }
        inputs.update(kwargs)
        return inputs
    
    def is_push_enabled(self) -> bool:
        """Check if push notifications are enabled."""
        return self.push_notifications.enabled
    
    def get_push_config(self) -> PushNotificationConfig:
        """Get push notification configuration."""
        return self.push_notifications
