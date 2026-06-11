#!/usr/bin/env python3
"""
Storage initialization script for Jules Inventory Platform.
Creates S3-compatible storage buckets (MinIO) if they don't exist.
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.storage import storage
from src.config import settings
import logging

logger = logging.getLogger(__name__)

def init_storage():
    """Initialize S3-compatible storage buckets."""
    logger.info("Initializing S3-compatible storage...")
    
    try:
        # Check connectivity
        logger.info(f"Connecting to S3 endpoint: {settings.S3_ENDPOINT_URL}")
        
        # Use the built-in ensure_buckets method
        storage.ensure_buckets()
        
        logger.info(f"✓ Verified/created bucket: {settings.BUCKET_MEDIA}")
        logger.info(f"✓ Verified/created bucket: {settings.BUCKET_DOCS}")
        logger.info("Storage initialization complete.")
        return True
        
    except Exception as e:
        logger.error(f"✗ Storage initialization failed: {e}")
        logger.error("\nPlease ensure:")
        logger.error("  1. MinIO or S3-compatible service is running")
        logger.error(f"  2. Endpoint is accessible: {settings.S3_ENDPOINT_URL}")
        logger.error("  3. Credentials are correct in .env")
        logger.error("\nYou can skip storage initialization and configure it later.")
        return False

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    success = init_storage()
    sys.exit(0 if success else 1)
