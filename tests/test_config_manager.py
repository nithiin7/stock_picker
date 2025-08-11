"""Tests for the configuration manager."""

import pytest
import os
from unittest.mock import patch
from stock_picker.config.config_manager import ConfigManager, PushNotificationConfig


class TestConfigManager:
    """Test cases for ConfigManager class."""
    
    @patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test_key_123',
        'PUSHOVER_USER': 'test_user',
        'PUSHOVER_TOKEN': 'test_token',
        'LOG_LEVEL': 'DEBUG',
        'MAX_COMPANIES': '5',
        'RESEARCH_DEPTH': 'expert',
        'DEFAULT_SECTOR': 'Healthcare'
    })
    def test_load_environment_success(self):
        """Test successful environment loading."""
        config = ConfigManager()
        
        assert config.openai_api_key == 'test_key_123'
        assert config.push_notifications.user_key == 'test_user'
        assert config.push_notifications.app_token == 'test_token'
        assert config.push_notifications.enabled is True
        assert config.log_level == 'DEBUG'
        assert config.crew.max_companies == 5
        assert config.crew.research_depth == 'expert'
        assert config.crew.default_sector == 'Healthcare'
    
    @patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test_key_123'
    }, clear=True)
    def test_load_environment_minimal(self):
        """Test environment loading with minimal required variables."""
        config = ConfigManager()
        
        assert config.openai_api_key == 'test_key_123'
        assert config.push_notifications.enabled is False
        assert config.crew.max_companies == 3
        assert config.crew.research_depth == 'comprehensive'
        assert config.crew.default_sector == 'Technology'
    
    @patch.dict(os.environ, {}, clear=True)
    def test_load_environment_missing_required(self):
        """Test error when required environment variable is missing."""
        with pytest.raises(ValueError, match="Required environment variable OPENAI_API_KEY is not set"):
            ConfigManager()
    
    @patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test_key_123',
        'MAX_COMPANIES': 'invalid'
    })
    def test_load_environment_invalid_integer(self):
        """Test error handling for invalid integer values."""
        with pytest.raises(ValueError):
            ConfigManager()
    
    def test_validate_success(self):
        """Test successful configuration validation."""
        with patch.dict(os.environ, {'OPENAI_API_KEY': 'test_key_123'}):
            config = ConfigManager()
            assert config.validate() is True
    
    def test_validate_failure_no_api_key(self):
        """Test validation failure when API key is missing."""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError):
                ConfigManager()
    
    @patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test_key_123',
        'MAX_COMPANIES': '0'
    })
    def test_validate_failure_invalid_max_companies(self):
        """Test validation failure for invalid max companies."""
        config = ConfigManager()
        assert config.validate() is False
    
    @patch.dict(os.environ, {
        'OPENAI_API_KEY': 'test_key_123',
        'RESEARCH_DEPTH': 'invalid_depth'
    })
    def test_validate_failure_invalid_research_depth(self):
        """Test validation failure for invalid research depth."""
        config = ConfigManager()
        assert config.validate() is False
    
    def test_get_crew_inputs(self):
        """Test getting crew inputs."""
        with patch.dict(os.environ, {'OPENAI_API_KEY': 'test_key_123'}):
            config = ConfigManager()
            
            # Test with default values
            inputs = config.get_crew_inputs()
            assert inputs['sector'] == 'Technology'
            assert inputs['max_companies'] == 3
            assert inputs['research_depth'] == 'comprehensive'
            assert inputs['push_notifications_enabled'] is False
            
            # Test with custom sector
            inputs = config.get_crew_inputs(sector='Finance')
            assert inputs['sector'] == 'Finance'
            
            # Test with additional kwargs
            inputs = config.get_crew_inputs(max_companies=5, custom_param='value')
            assert inputs['max_companies'] == 5
            assert inputs['custom_param'] == 'value'
    
    def test_is_push_enabled(self):
        """Test push notification enabled check."""
        with patch.dict(os.environ, {
            'OPENAI_API_KEY': 'test_key_123',
            'PUSHOVER_USER': 'user',
            'PUSHOVER_TOKEN': 'token'
        }):
            config = ConfigManager()
            assert config.is_push_enabled() is True
        
        with patch.dict(os.environ, {'OPENAI_API_KEY': 'test_key_123'}):
            config = ConfigManager()
            assert config.is_push_enabled() is False
    
    def test_get_push_config(self):
        """Test getting push notification configuration."""
        with patch.dict(os.environ, {
            'OPENAI_API_KEY': 'test_key_123',
            'PUSHOVER_USER': 'user',
            'PUSHOVER_TOKEN': 'token'
        }):
            config = ConfigManager()
            push_config = config.get_push_config()
            
            assert isinstance(push_config, PushNotificationConfig)
            assert push_config.user_key == 'user'
            assert push_config.app_token == 'token'
            assert push_config.enabled is True


class TestPushNotificationConfig:
    """Test cases for PushNotificationConfig dataclass."""
    
    def test_push_notification_config_defaults(self):
        """Test default values for push notification config."""
        config = PushNotificationConfig(user_key=None, app_token=None)
        
        assert config.user_key is None
        assert config.app_token is None
        assert config.enabled is False
    
    def test_push_notification_config_enabled(self):
        """Test enabled state for push notification config."""
        config = PushNotificationConfig(user_key='user', app_token='token')
        
        assert config.user_key == 'user'
        assert config.app_token == 'token'
        assert config.enabled is True
