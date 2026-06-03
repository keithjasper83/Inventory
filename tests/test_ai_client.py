import pytest
from unittest.mock import AsyncMock, patch
from src.ai import AIClient
import asyncio

def test_resolve_url_intent_exception():
    client = AIClient()
    client.base_url = "http://test"

    with patch("src.ai.httpx.AsyncClient") as mock_client:
        mock_instance = mock_client.return_value.__aenter__.return_value
        mock_instance.post = AsyncMock(side_effect=Exception("Test Exception"))

        result = asyncio.run(client.resolve_url_intent("http://example.com"))

        assert result == {"intent": "unknown", "confidence": 0.0}
