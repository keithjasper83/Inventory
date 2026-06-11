import pytest
from unittest.mock import patch, MagicMock
from src.settings_manager import SettingsManager
from src.models import SystemSetting

@pytest.fixture
def settings_manager():
    return SettingsManager()

@patch("src.settings_manager.SessionLocal")
def test_get_default_value(mock_session_local, settings_manager):
    mock_db = MagicMock()
    mock_session_local.return_value = mock_db
    mock_db.query.return_value.filter.return_value.first.return_value = None

    value = settings_manager.get("ai_confidence_threshold")
    assert value == 0.95

@patch("src.settings_manager.SessionLocal")
def test_get_custom_default_value(mock_session_local, settings_manager):
    mock_db = MagicMock()
    mock_session_local.return_value = mock_db
    mock_db.query.return_value.filter.return_value.first.return_value = None

    value = settings_manager.get("non_existent_key", default="fallback")
    assert value == "fallback"

@patch("src.settings_manager.SessionLocal")
def test_get_db_value(mock_session_local, settings_manager):
    mock_db = MagicMock()
    mock_session_local.return_value = mock_db
    mock_setting = SystemSetting(key="ai_confidence_threshold", value=0.8)
    mock_db.query.return_value.filter.return_value.first.return_value = mock_setting

    value = settings_manager.get("ai_confidence_threshold")
    assert value == 0.8

@patch("src.settings_manager.SessionLocal")
def test_set_new_value(mock_session_local, settings_manager):
    mock_db = MagicMock()
    mock_session_local.return_value = mock_db
    mock_db.query.return_value.filter.return_value.first.return_value = None

    settings_manager.set("new_key", "new_value")

    mock_db.add.assert_called_once()
    added_setting = mock_db.add.call_args[0][0]
    assert added_setting.key == "new_key"
    assert added_setting.value == "new_value"
    mock_db.commit.assert_called_once()

@patch("src.settings_manager.SessionLocal")
def test_set_existing_value(mock_session_local, settings_manager):
    mock_db = MagicMock()
    mock_session_local.return_value = mock_db
    mock_setting = SystemSetting(key="existing_key", value="old_value")
    mock_db.query.return_value.filter.return_value.first.return_value = mock_setting

    settings_manager.set("existing_key", "new_value")

    assert mock_setting.value == "new_value"
    mock_db.add.assert_not_called()
    mock_db.commit.assert_called_once()

@patch("src.settings_manager.SessionLocal")
def test_get_all(mock_session_local, settings_manager):
    mock_db = MagicMock()
    mock_session_local.return_value = mock_db

    mock_setting1 = SystemSetting(key="ai_confidence_threshold", value=0.8)
    mock_setting2 = SystemSetting(key="scrape_timeout", value=120)

    mock_db.query.return_value.filter.return_value.all.return_value = [mock_setting1, mock_setting2]

    all_settings = settings_manager.get_all()

    assert all_settings["ai_confidence_threshold"] == 0.8
    assert all_settings["scrape_timeout"] == 120
    assert all_settings["presigned_url_expiry"] == 3600
    assert all_settings["rq_retry_max"] == 3
