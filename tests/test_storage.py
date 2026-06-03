import pytest
from unittest.mock import patch, MagicMock
from botocore.exceptions import ClientError
from src.storage import storage

def test_get_presigned_url_client_error():
    with patch.object(storage.s3_client, 'generate_presigned_url') as mock_generate:
        # ClientError requires error_response and operation_name
        error_response = {'Error': {'Code': '500', 'Message': 'Error Message'}}
        mock_generate.side_effect = ClientError(error_response, 'generate_presigned_url')

        with patch('src.storage.logger.error') as mock_logger, \
             patch('src.storage.settings_manager.get', return_value=3600):
            result = storage.get_presigned_url('test_key')

            assert result is None
            mock_logger.assert_called_once()
            args, _ = mock_logger.call_args
            assert "Error generating presigned URL" in args[0]
