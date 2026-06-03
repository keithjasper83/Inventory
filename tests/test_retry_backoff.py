import pytest
from unittest.mock import patch, MagicMock, call
from src.tasks import retry_with_backoff

def test_retry_success_first_try():
    mock_func = MagicMock(return_value="success")
    decorated = retry_with_backoff(max_retries=3)(mock_func)

    with patch('src.tasks.time.sleep') as mock_sleep:
        result = decorated()

    assert result == "success"
    assert mock_func.call_count == 1
    mock_sleep.assert_not_called()

def test_retry_success_after_failures():
    mock_func = MagicMock(side_effect=[ValueError("fail 1"), ValueError("fail 2"), "success"])
    decorated = retry_with_backoff(max_retries=3, initial_backoff=1.0, backoff_multiplier=2.0)(mock_func)

    with patch('src.tasks.time.sleep') as mock_sleep:
        result = decorated()

    assert result == "success"
    assert mock_func.call_count == 3
    # First failure -> sleep(1.0)
    # Second failure -> sleep(2.0)
    mock_sleep.assert_has_calls([call(1.0), call(2.0)])

def test_retry_always_fails():
    mock_func = MagicMock(side_effect=ValueError("always fails"))
    decorated = retry_with_backoff(max_retries=3, initial_backoff=1.0, backoff_multiplier=2.0)(mock_func)

    with patch('src.tasks.time.sleep') as mock_sleep:
        with pytest.raises(ValueError, match="always fails"):
            decorated()

    assert mock_func.call_count == 3
    mock_sleep.assert_has_calls([call(1.0), call(2.0)])
