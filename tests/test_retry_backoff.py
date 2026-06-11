import pytest
import time
from unittest.mock import patch, MagicMock
from src.tasks import retry_with_backoff
import asyncio

class TestRetryMechanism:
    def test_retry_success_on_first_attempt(self):
        call_count = 0
        @retry_with_backoff(max_retries=3)
        def successful_function():
            nonlocal call_count
            call_count += 1
            return "success"

        assert successful_function() == "success"
        assert call_count == 1

    def test_retry_success_after_failures(self):
        call_count = 0
        @retry_with_backoff(max_retries=3, initial_backoff=0.01)
        def flaky_function():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ConnectionError("Temporary failure")
            return "success"

        assert flaky_function() == "success"
        assert call_count == 3

    def test_retry_exhausts_attempts(self):
        call_count = 0
        @retry_with_backoff(max_retries=3, initial_backoff=0.01)
        def always_fails():
            nonlocal call_count
            call_count += 1
            raise RuntimeError("Permanent failure")

        with pytest.raises(RuntimeError, match="Permanent failure"):
            always_fails()
        assert call_count == 3

    def test_retry_success_on_first_attempt_async(self):
        call_count = 0
        @retry_with_backoff(max_retries=3)
        async def successful_function():
            nonlocal call_count
            call_count += 1
            return "success"

        assert asyncio.run(successful_function()) == "success"
        assert call_count == 1

    def test_retry_success_after_failures_async(self):
        call_count = 0
        @retry_with_backoff(max_retries=3, initial_backoff=0.01)
        async def flaky_function():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ConnectionError("Temporary failure")
            return "success"

        assert asyncio.run(flaky_function()) == "success"
        assert call_count == 3

    def test_retry_exhausts_attempts_async(self):
        call_count = 0
        @retry_with_backoff(max_retries=3, initial_backoff=0.01)
        async def always_fails():
            nonlocal call_count
            call_count += 1
            raise RuntimeError("Permanent failure")

        with pytest.raises(RuntimeError, match="Permanent failure"):
            asyncio.run(always_fails())
        assert call_count == 3
