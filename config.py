"""
Configuration module for CoStar Monitor

Contains all configuration constants, settings, and environment-based parameters
to improve code organization and maintainability.
"""

import os
from dataclasses import dataclass
from typing import Optional
from pathlib import Path


@dataclass
class MonitoringConfig:
    """Configuration settings for network monitoring and data collection"""
    
    # CoStar platform URLs
    COSTAR_DOMAIN: str = "https://product.costar.com"
    GATEWAY_DOMAIN: str = "https://gateway.costar.com"
    LOGIN_URL: str = f"{COSTAR_DOMAIN}/"
    HOME_URL: str = f"{COSTAR_DOMAIN}/home/"
    
    # Survey API endpoints
    SURVEYS_API_URL: str = f"{COSTAR_DOMAIN}/bff2/saved-searches/surveys"
    SURVEY_DETAIL_API_URL: str = f"{COSTAR_DOMAIN}/bff2/saved-searches/detail"
    
    # Form element selectors
    LOGIN_FORM_ID: str = "signinform"
    USERNAME_INPUT_ID: str = "username"
    PASSWORD_INPUT_ID: str = "password"
    LOGIN_BUTTON_ID: str = "loginButton"
    
    # Memory management settings
    MAX_REQUESTS_IN_MEMORY: int = 10000
    REQUESTS_BATCH_SIZE: int = 1000
    
    # Performance and timing settings
    COLLECTION_INTERVAL: int = 5  # seconds between data collection
    SAVE_INTERVAL: int = 30       # seconds between saves
    URL_CHECK_INTERVAL: int = 2   # seconds between URL checks during login
    
    # Retry and error handling
    MAX_RETRIES: int = 3
    MAX_CONSECUTIVE_ERRORS: int = 5
    RETRY_BASE_DELAY: float = 1.0  # base delay for exponential backoff
    
    # Timeouts
    FORM_LOAD_TIMEOUT: int = 10   # seconds to wait for form elements
    ELEMENT_TIMEOUT: int = 5      # seconds to wait for individual elements
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = '%(asctime)s - %(levelname)s - %(message)s'
    LOG_FILE: str = 'costar_monitor.log'
    
    # Session management
    SESSIONS_DIR: str = "sessions"
    
    # Export settings
    NETWORK_DATA_DIR: str = "network_data"
    EXPORTS_DIR: str = "exports"
    LOGS_DIR: str = "logs"
    SURVEYS_DIR: str = "surveys"
    
    # Feature toggles
    ENABLE_NETWORK_MONITORING: bool = True
    ENABLE_SURVEY_DOWNLOAD: bool = True


@dataclass
class EnvironmentConfig:
    """Environment-based configuration from .env file"""
    
    def __init__(self):
        self.username: Optional[str] = os.getenv('COSTAR_USERNAME')
        self.password: Optional[str] = os.getenv('COSTAR_PW')
        
        # Optional environment overrides
        self.log_level: str = os.getenv('LOG_LEVEL', MonitoringConfig.LOG_LEVEL)
        self.max_requests: int = int(os.getenv('MAX_REQUESTS_IN_MEMORY', MonitoringConfig.MAX_REQUESTS_IN_MEMORY))
        self.collection_interval: int = int(os.getenv('COLLECTION_INTERVAL', MonitoringConfig.COLLECTION_INTERVAL))
        self.save_interval: int = int(os.getenv('SAVE_INTERVAL', MonitoringConfig.SAVE_INTERVAL))
        
        # Feature toggles from environment
        self.enable_network_monitoring: bool = os.getenv('ENABLE_NETWORK_MONITORING', 'true').lower() == 'true'
        self.enable_survey_download: bool = os.getenv('ENABLE_SURVEY_DOWNLOAD', 'true').lower() == 'true'
        
    def validate(self) -> None:
        """Validate that required environment variables are set"""
        if not self.username or not self.password:
            raise ValueError(
                "COSTAR_USERNAME and COSTAR_PW environment variables must be set. "
                "Please create a .env file with these credentials."
            )


class ConfigManager:
    """Central configuration manager combining all settings"""
    
    def __init__(self):
        self.monitoring = MonitoringConfig()
        self.environment = EnvironmentConfig()
        
        # Apply environment overrides
        self._apply_environment_overrides()
        
        # Validate configuration
        self.environment.validate()
    
    def _apply_environment_overrides(self) -> None:
        """Apply environment variable overrides to monitoring config"""
        self.monitoring.LOG_LEVEL = self.environment.log_level
        self.monitoring.MAX_REQUESTS_IN_MEMORY = self.environment.max_requests
        self.monitoring.COLLECTION_INTERVAL = self.environment.collection_interval
        self.monitoring.SAVE_INTERVAL = self.environment.save_interval
        self.monitoring.ENABLE_NETWORK_MONITORING = self.environment.enable_network_monitoring
        self.monitoring.ENABLE_SURVEY_DOWNLOAD = self.environment.enable_survey_download
    
    def get_session_dir(self, session_id: str) -> Path:
        """Get the full path for a session directory"""
        return Path(self.monitoring.SESSIONS_DIR) / session_id
    
    def get_export_formats(self) -> dict:
        """Get supported export formats and their extensions"""
        return {
            'json': '.json',
            'csv': '.csv',
            'log': '.log'
        }


# Global configuration instance
config = ConfigManager()