import time
import os
import sys

# Add src to python path
sys.path.insert(0, os.path.abspath('.'))
os.environ['TEST_MODE'] = '1'

from unittest.mock import MagicMock, patch, AsyncMock
from src.tasks import scrape_item_task
from src.models import Item

@patch("src.tasks.SessionLocal")
@patch("src.tasks.storage")
@patch("src.tasks.ai_client")
@patch("requests.get")
@patch("src.tasks.settings_manager")
def benchmark_scrape(mock_settings, mock_get, mock_ai, mock_storage, mock_session_cls):
    mock_settings.get.return_value = 30

    # Setup Mock DB
    mock_db = MagicMock()
    mock_session_cls.return_value = mock_db

    item = Item(id=1, name="Resistor 10k", is_draft=True, data={}, pending_changes={"ocr_text": "Resistor 10k"})
    mock_db.query.return_value.filter.return_value.first.return_value = item

    mock_ai.find_product_url = AsyncMock(return_value="http://example.com/resistor")
    mock_ai.scrape_url = AsyncMock(return_value={
        "pdf_snapshot": "http://example.com/snap.pdf",
        "datasheets": [f"http://example.com/datasheet_{i}.pdf" for i in range(5)]
    })

    def delayed_get(*args, **kwargs):
        time.sleep(0.5) # Simulate 0.5s network delay
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.content = b"fake pdf content"
        return mock_response

    mock_get.side_effect = delayed_get

    start_time = time.time()
    scrape_item_task(1)
    end_time = time.time()

    elapsed = end_time - start_time
    print(f"Elapsed time: {elapsed:.2f} seconds")
    return elapsed

if __name__ == "__main__":
    benchmark_scrape()
