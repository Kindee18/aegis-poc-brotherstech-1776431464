import pytest
from src.main import CloudManager, MockS3Client


class TestCloudManager:
    def test_upload_to_s3(self, capsys):
        mock_s3 = MockS3Client()
        manager = CloudManager(s3_client=mock_s3)
        manager.upload_to_s3('test_file.txt', 'test_bucket', 'test_key.txt')
        captured = capsys.readouterr()
        assert "Mock: Uploading test_file.txt to test_bucket/test_key.txt" in captured.out

    def test_download_from_s3(self, capsys):
        mock_s3 = MockS3Client()
        manager = CloudManager(s3_client=mock_s3)
        manager.download_from_s3('test_bucket', 'test_key.txt', 'downloaded_file.txt')
        captured = capsys.readouterr()
        assert "Mock: Downloading test_bucket/test_key.txt to downloaded_file.txt" in captured.out