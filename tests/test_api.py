from src.models import Category, Location

def test_new_item_page(client, mock_db_session):
    # Setup mock returns
    mock_db_session.query.return_value.all.return_value = [
        Category(id=1, name="Test Cat", slug="test-cat"),
        Location(id=1, name="Test Loc", slug="test-loc")
    ]

    response = client.get("/new")
    assert response.status_code == 200
    assert "New Item" in response.text
    assert "Test Cat" in response.text

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_readiness_check(client):
    # In tests, deps may mock out or fail gracefully if test_db is not fully loaded with S3
    response = client.get("/readiness")
    assert response.status_code in [200, 503]
    assert "checks" in response.json()

from unittest.mock import patch, AsyncMock

def test_ai_redirect_vulnerability(client):
    with patch("src.main.ai_client.resolve_url_intent", new_callable=AsyncMock) as mock_resolve:
        # 1. Absolute URL should result in 404 (not a redirect)
        mock_resolve.return_value = {"action": "redirect", "confidence": 0.9, "url": "http://evil.com"}
        response = client.get("/non-existent-path-1", follow_redirects=False)
        assert response.status_code == 404
        assert b"evil.com" not in response.content

        # 2. Protocol-relative URL should result in 404
        mock_resolve.return_value = {"action": "redirect", "confidence": 0.9, "url": "//evil.com"}
        response = client.get("/non-existent-path-2", follow_redirects=False)
        assert response.status_code == 404
        assert b"evil.com" not in response.content

        # 3. Valid relative URL should result in a redirect
        mock_resolve.return_value = {"action": "redirect", "confidence": 0.9, "url": "/valid-path"}
        response = client.get("/non-existent-path-3", follow_redirects=False)
        assert response.status_code == 307
        assert response.headers["location"] == "/valid-path"
