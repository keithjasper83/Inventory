import time

import unittest
from unittest.mock import patch, MagicMock

class DummySettingsManager:
    def __init__(self):
        self.count = 0
    def get(self, key, default):
        time.sleep(0.01) # Simulate DB query overhead
        self.count += 1
        return default

settings_manager = DummySettingsManager()

def save_doc_old(doc_url, prefix="doc"):
    try:
        timeout = settings_manager.get("scrape_timeout", 30)
        # simulating requests.get
        pass
    except Exception as e:
        pass

def save_doc_new(doc_url, timeout, prefix="doc"):
    try:
        # simulating requests.get
        pass
    except Exception as e:
        pass

def test_performance():
    urls = [f"url{i}" for i in range(100)]

    # Old way
    start = time.time()
    for url in urls:
        save_doc_old(url)
    old_time = time.time() - start

    # New way
    start = time.time()
    timeout = settings_manager.get("scrape_timeout", 30)
    for url in urls:
        save_doc_new(url, timeout)
    new_time = time.time() - start

    print(f"Old Time: {old_time}")
    print(f"New Time: {new_time}")
    print(f"Improvement: {(old_time - new_time)/old_time*100:.2f}%")

if __name__ == '__main__':
    test_performance()
