import os; os.environ["TEST_MODE"] = "1"
import pytest
from unittest.mock import patch, MagicMock
from botocore.exceptions import ClientError
from src.storage import StorageService

@patch('boto3.client')
def test_ensure_buckets_creates_on_client_error(mock_boto_client):
    # Arrange
    mock_s3 = MagicMock()
    mock_boto_client.return_value = mock_s3

    # Configure head_bucket to raise ClientError
    error_response = {'Error': {'Code': '404', 'Message': 'Not Found'}}
    mock_s3.head_bucket.side_effect = ClientError(error_response, 'HeadBucket')

    # Initialize service and call method
    storage = StorageService()
    storage.ensure_buckets()

    # Assert
    assert mock_s3.head_bucket.call_count == 2
    assert mock_s3.create_bucket.call_count == 2

    # Verify the correct buckets were created
    mock_s3.create_bucket.assert_any_call(Bucket=storage.bucket_media)
    mock_s3.create_bucket.assert_any_call(Bucket=storage.bucket_docs)
