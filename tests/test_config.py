import pytest
from unittest.mock import patch
from src.config import validate_production_config

def test_validate_production_config_all_defaults():
    with patch('src.config.settings') as mock_settings:
        mock_settings.SECRET_KEY = "supersecretkey"
        mock_settings.DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/db"
        mock_settings.S3_ACCESS_KEY = "minioadmin"
        mock_settings.S3_SECRET_KEY = "minioadmin"
        mock_settings.TEST_MODE = True

        with pytest.raises(ValueError) as excinfo:
            validate_production_config()

        error_message = str(excinfo.value)
        assert "SECRET_KEY is using default value" in error_message
        assert "DATABASE_URL contains default credentials" in error_message
        assert "S3_ACCESS_KEY is using default value" in error_message
        assert "S3_SECRET_KEY is using default value" in error_message
        assert "TEST_MODE is enabled - must be disabled for production" in error_message

def test_validate_production_config_secure():
    with patch('src.config.settings') as mock_settings:
        mock_settings.SECRET_KEY = "secure_key_123"
        mock_settings.DATABASE_URL = "postgresql+psycopg://user:pass@localhost:5432/db"
        mock_settings.S3_ACCESS_KEY = "secure_access_key"
        mock_settings.S3_SECRET_KEY = "secure_secret_key"
        mock_settings.TEST_MODE = False

        # Should not raise an exception
        validate_production_config()

def test_validate_production_config_single_error():
    with patch('src.config.settings') as mock_settings:
        mock_settings.SECRET_KEY = "secure_key_123"
        mock_settings.DATABASE_URL = "postgresql+psycopg://user:pass@localhost:5432/db"
        mock_settings.S3_ACCESS_KEY = "secure_access_key"
        mock_settings.S3_SECRET_KEY = "secure_secret_key"
        mock_settings.TEST_MODE = True

        with pytest.raises(ValueError) as excinfo:
            validate_production_config()

        error_message = str(excinfo.value)
        assert "SECRET_KEY is using default value" not in error_message
        assert "TEST_MODE is enabled - must be disabled for production" in error_message
