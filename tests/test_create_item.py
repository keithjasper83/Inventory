import pytest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

def test_create_item_enqueue_exception(client, mock_db_session):
    # The view needs mock location and category query results possibly
    from src.models import Item, Location, Media

    # Let's mock db.add so it sets an id on the created objects
    def mock_add(obj):
        if isinstance(obj, Item):
            obj.id = 99
            obj.slug = "test-item"
        elif isinstance(obj, Media):
            obj.id = 100
    mock_db_session.add.side_effect = mock_add

    with patch("src.routers.items.q.enqueue") as mock_enqueue:
        mock_enqueue.side_effect = Exception("Queue error")

        with patch("src.routers.items.run_in_threadpool") as mock_run_in_threadpool:
            mock_run_in_threadpool.return_value = None

            with patch("src.routers.items.storage.upload_file") as mock_upload_file:
                mock_upload_file.return_value = "fake-key"

                response = client.post(
                    "/items",
                    data={
                        "name": "Test Item",
                        "location_id": "1",
                        "quantity": "1"
                    },
                    files={
                        "photo": ("test.jpg", b"fake_image_data", "image/jpeg")
                    },
                    follow_redirects=False # httpx TestClient uses follow_redirects instead of allow_redirects
                )

                assert response.status_code == 303
                assert response.headers["location"].startswith("/i/test-item") or response.headers["location"].startswith("/p/")
