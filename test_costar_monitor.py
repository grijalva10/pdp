"""
Comprehensive test suite for CoStar Monitor

Tests all core functionality including configuration, data processing,
network monitoring, error handling, and utility functions.
"""

import pytest
import asyncio
import json
import tempfile
from pathlib import Path
from datetime import datetime, timedelta
from unittest.mock import Mock, AsyncMock, patch, MagicMock
from typing import Dict, Any, List

# Import modules to test
from config import ConfigManager, MonitoringConfig, EnvironmentConfig
from utils import (
    DataProcessor, NetworkAnalyzer, ExportManager, 
    DataValidator, FileManager
)
from costar_monitor import CoStarMonitor


class TestConfigManager:
    """Test configuration management functionality"""
    
    def test_config_initialization(self):
        """Test that configuration initializes correctly"""
        config = ConfigManager()
        assert config.monitoring.COSTAR_DOMAIN == "https://product.costar.com"
        assert config.monitoring.MAX_REQUESTS_IN_MEMORY == 10000
        assert config.monitoring.COLLECTION_INTERVAL == 5
    
    def test_environment_validation(self):
        """Test environment variable validation"""
        with patch.dict('os.environ', {}, clear=True):
            with pytest.raises(ValueError, match="COSTAR_USERNAME and COSTAR_PW"):
                EnvironmentConfig().validate()
    
    def test_session_directory_creation(self):
        """Test session directory path generation"""
        config = ConfigManager()
        session_dir = config.get_session_dir("test_session")
        assert isinstance(session_dir, Path)
        assert "test_session" in str(session_dir)


class TestDataProcessor:
    """Test data processing utilities"""
    
    def test_extract_api_endpoint(self):
        """Test API endpoint extraction from URLs"""
        # Test API endpoint extraction
        url1 = "https://product.costar.com/api/v1/search?query=test"
        assert DataProcessor.extract_api_endpoint(url1) == "/api/v1/search"
        
        # Test non-API URL
        url2 = "https://product.costar.com/dashboard?tab=recent"
        assert DataProcessor.extract_api_endpoint(url2) == "/dashboard"
        
        # Test edge cases
        assert DataProcessor.extract_api_endpoint("") == ""
        assert DataProcessor.extract_api_endpoint("invalid-url") == "invalid-url"
    
    def test_calculate_request_hash(self):
        """Test request hash calculation for duplicate detection"""
        request1 = {
            'url': 'https://api.example.com/data',
            'method': 'GET',
            'body': None
        }
        request2 = {
            'url': 'https://api.example.com/data',
            'method': 'GET',
            'body': None
        }
        request3 = {
            'url': 'https://api.example.com/data',
            'method': 'POST',
            'body': 'test'
        }
        
        hash1 = DataProcessor.calculate_request_hash(request1)
        hash2 = DataProcessor.calculate_request_hash(request2)
        hash3 = DataProcessor.calculate_request_hash(request3)
        
        assert hash1 == hash2  # Same requests should have same hash
        assert hash1 != hash3  # Different requests should have different hashes
    
    def test_extract_timing_info(self):
        """Test timing information extraction"""
        request_with_response = {
            'timestamp': '2024-01-01T12:00:00Z',
            'response': {
                'duration': 150,
                'status': 200,
                'responseText': 'test response'
            }
        }
        
        timing = DataProcessor.extract_timing_info(request_with_response)
        assert timing['duration_ms'] == 150
        assert timing['status_code'] == 200
        assert timing['response_size'] == len('test response')
    
    def test_group_requests_by_endpoint(self):
        """Test request grouping by endpoint"""
        requests = [
            {'url': 'https://api.example.com/api/v1/users'},
            {'url': 'https://api.example.com/api/v1/posts'},
            {'url': 'https://api.example.com/api/v1/users?id=123'},
        ]
        
        grouped = DataProcessor.group_requests_by_endpoint(requests)
        assert len(grouped) == 2  # users and posts endpoints
        assert len(grouped['/api/v1/users']) == 2
        assert len(grouped['/api/v1/posts']) == 1


class TestDataValidator:
    """Test data validation utilities"""
    
    def test_validate_request_data_valid(self):
        """Test validation of valid request data"""
        valid_request = {
            'timestamp': '2024-01-01T12:00:00Z',
            'url': 'https://example.com/api/test',
            'method': 'GET',
            'type': 'fetch'
        }
        
        is_valid, errors = DataValidator.validate_request_data(valid_request)
        assert is_valid
        assert len(errors) == 0
    
    def test_validate_request_data_invalid(self):
        """Test validation of invalid request data"""
        invalid_request = {
            'timestamp': 'invalid-timestamp',
            'url': 'not-a-url',
            'method': 'INVALID_METHOD'
            # Missing 'type' field
        }
        
        is_valid, errors = DataValidator.validate_request_data(invalid_request)
        assert not is_valid
        assert len(errors) > 0
        assert any('Missing required field: type' in error for error in errors)
        assert any('Invalid URL format' in error for error in errors)
        assert any('Invalid timestamp format' in error for error in errors)
        assert any('Invalid HTTP method' in error for error in errors)
    
    def test_clean_request_data(self):
        """Test request data cleaning and normalization"""
        messy_request = {
            'timestamp': '2024-01-01T12:00:00Z',
            'url': '  https://example.com/api/test  ',
            'method': 'get',
            'response': 'not-a-dict'
        }
        
        cleaned = DataValidator.clean_request_data(messy_request)
        assert cleaned['url'] == 'https://example.com/api/test'  # Trimmed
        assert cleaned['method'] == 'GET'  # Uppercase
        assert isinstance(cleaned['response'], dict)  # Converted to dict


class TestNetworkAnalyzer:
    """Test network analysis utilities"""
    
    def test_detect_api_patterns(self):
        """Test API pattern detection"""
        requests = [
            {'url': 'https://example.com/api/auth/login', 'method': 'POST'},
            {'url': 'https://example.com/api/search?q=test', 'method': 'GET'},
            {'url': 'https://example.com/api/upload', 'method': 'POST'},
            {'url': 'https://example.com/api/data', 'method': 'GET'},
        ]
        
        patterns = NetworkAnalyzer.detect_api_patterns(requests)
        assert patterns['authentication_requests'] == 1
        assert patterns['search_requests'] == 1
        assert patterns['upload_requests'] == 1
        assert patterns['data_fetch_requests'] == 1
    
    def test_generate_performance_report(self):
        """Test performance report generation"""
        requests = [
            {
                'url': 'https://example.com/api/test',
                'method': 'GET',
                'timestamp': '2024-01-01T12:00:00Z',
                'response': {'duration': 100, 'status': 200}
            },
            {
                'url': 'https://example.com/api/test',
                'method': 'GET',
                'timestamp': '2024-01-01T12:00:01Z',
                'response': {'duration': 200, 'status': 200}
            }
        ]
        
        report = NetworkAnalyzer.generate_performance_report(requests)
        assert 'summary' in report
        assert 'performance' in report
        assert 'endpoints' in report
        assert report['summary']['total_requests'] == 2
        assert report['performance']['avg_response_time_ms'] == 150


class TestFileManager:
    """Test file management utilities"""
    
    def test_save_and_load_compressed_json(self):
        """Test compressed JSON save/load functionality"""
        test_data = {'test': 'data', 'numbers': [1, 2, 3]}
        
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / 'test.json'
            
            # Save compressed
            FileManager.save_compressed_json(test_data, file_path)
            
            # Check file exists with .gz extension
            assert (Path(str(file_path) + '.gz')).exists()
            
            # Load and verify
            loaded_data = FileManager.load_compressed_json(Path(str(file_path) + '.gz'))
            assert loaded_data == test_data
    
    def test_ensure_directory_exists(self):
        """Test directory creation"""
        with tempfile.TemporaryDirectory() as temp_dir:
            test_dir = Path(temp_dir) / 'new_dir' / 'nested'
            FileManager.ensure_directory_exists(test_dir)
            assert test_dir.exists()
            assert test_dir.is_dir()
    
    def test_get_file_size_mb(self):
        """Test file size calculation"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as temp_file:
            temp_file.write('test content' * 1000)
            temp_path = Path(temp_file.name)
        
        try:
            size_mb = FileManager.get_file_size_mb(temp_path)
            assert size_mb > 0
        finally:
            temp_path.unlink()


class TestCoStarMonitor:
    """Test main CoStarMonitor class functionality"""
    
    @pytest.fixture
    def mock_config(self):
        """Fixture to provide mock configuration"""
        with patch.dict('os.environ', {
            'COSTAR_USERNAME': 'test_user',
            'COSTAR_PW': 'test_password'
        }):
            with patch('config.config') as mock_config:
                mock_config.environment.username = 'test_user'
                mock_config.environment.password = 'test_password'
                mock_config.monitoring.LOG_LEVEL = 'INFO'
                mock_config.monitoring.LOG_FORMAT = 'test format'
                mock_config.monitoring.LOG_FILE = 'test.log'
                mock_config.monitoring.MAX_RETRIES = 3
                mock_config.monitoring.RETRY_BASE_DELAY = 1.0
                mock_config.get_session_dir.return_value = Path('test_session')
                yield mock_config
    
    def test_costar_monitor_initialization(self, mock_config):
        """Test CoStarMonitor initialization"""
        with patch('costar_monitor.config', mock_config):
            monitor = CoStarMonitor()
            assert monitor.username == 'test_user'
            assert monitor.password == 'test_password'
            assert monitor.network_requests == []
            assert 'session_start_time' in monitor.monitoring_stats
    
    def test_create_session_directory(self, mock_config):
        """Test session directory creation"""
        with patch('costar_monitor.config', mock_config):
            monitor = CoStarMonitor()
            
            with patch.object(monitor, 'logger'):
                with tempfile.TemporaryDirectory() as temp_dir:
                    mock_config.get_session_dir.return_value = Path(temp_dir) / 'test_session'
                    mock_config.monitoring.NETWORK_DATA_DIR = 'network_data'
                    mock_config.monitoring.LOGS_DIR = 'logs'
                    mock_config.monitoring.EXPORTS_DIR = 'exports'
                    
                    monitor.create_session_directory()
                    
                    assert monitor.session_id is not None
                    assert monitor.session_dir is not None
    
    def test_update_monitoring_stats(self, mock_config):
        """Test monitoring statistics updates"""
        with patch('costar_monitor.config', mock_config):
            monitor = CoStarMonitor()
            
            test_requests = [
                {
                    'url': 'https://example.com/api/test',
                    'response': {'duration': 100, 'status': 200}
                },
                {
                    'url': 'https://example.com/api/error',
                    'response': {'duration': 50, 'status': 500}
                }
            ]
            
            monitor._update_monitoring_stats(test_requests)
            
            assert monitor.monitoring_stats['total_requests_captured'] == 2
            assert monitor.monitoring_stats['error_count'] == 1
            assert len(monitor.monitoring_stats['unique_endpoints']) == 2
            assert monitor.monitoring_stats['average_response_time'] == 75
    
    def test_get_monitoring_summary(self, mock_config):
        """Test monitoring summary generation"""
        with patch('costar_monitor.config', mock_config):
            monitor = CoStarMonitor()
            monitor.session_id = 'test_session'
            monitor.monitoring_stats['total_requests_captured'] = 10
            monitor.monitoring_stats['error_count'] = 2
            monitor.monitoring_stats['unique_endpoints'] = {'endpoint1', 'endpoint2'}
            monitor.monitoring_stats['average_response_time'] = 150.5
            
            summary = monitor.get_monitoring_summary()
            
            assert summary['session_id'] == 'test_session'
            assert summary['total_requests'] == 10
            assert summary['error_count'] == 2
            assert summary['unique_endpoints'] == 2
            assert summary['error_rate'] == 0.2
            assert summary['average_response_time_ms'] == 150.5
    
    @pytest.mark.asyncio
    async def test_retry_async_operation_success(self, mock_config):
        """Test successful async operation retry"""
        with patch('costar_monitor.config', mock_config):
            monitor = CoStarMonitor()
            
            async def success_operation():
                return "success"
            
            result = await monitor.retry_async_operation(success_operation)
            assert result == "success"
    
    @pytest.mark.asyncio
    async def test_retry_async_operation_failure(self, mock_config):
        """Test failed async operation retry"""
        with patch('costar_monitor.config', mock_config):
            monitor = CoStarMonitor()
            call_count = 0
            
            async def failing_operation():
                nonlocal call_count
                call_count += 1
                raise Exception("Test failure")
            
            with pytest.raises(Exception, match="Test failure"):
                await monitor.retry_async_operation(failing_operation, max_retries=2, delay=0.01)
            
            assert call_count == 3  # Initial attempt + 2 retries


class TestIntegration:
    """Integration tests combining multiple components"""
    
    @pytest.fixture
    def sample_network_data(self):
        """Fixture providing sample network request data"""
        return [
            {
                'id': 1,
                'timestamp': '2024-01-01T12:00:00Z',
                'url': 'https://product.costar.com/api/auth/login',
                'method': 'POST',
                'type': 'fetch',
                'body': '{"username": "test"}',
                'response': {
                    'status': 200,
                    'duration': 150,
                    'body': '{"token": "abc123"}',
                    'contentType': 'application/json'
                }
            },
            {
                'id': 2,
                'timestamp': '2024-01-01T12:00:05Z',
                'url': 'https://product.costar.com/api/search?q=office',
                'method': 'GET',
                'type': 'xhr',
                'response': {
                    'status': 200,
                    'duration': 200,
                    'body': '{"results": []}',
                    'contentType': 'application/json'
                }
            },
            {
                'id': 3,
                'timestamp': '2024-01-01T12:00:10Z',
                'url': 'https://product.costar.com/api/data/failed',
                'method': 'GET',
                'type': 'fetch',
                'response': {
                    'status': 500,
                    'duration': 1000,
                    'error': 'Internal Server Error'
                }
            }
        ]
    
    def test_full_data_processing_pipeline(self, sample_network_data):
        """Test complete data processing pipeline"""
        # Validate all requests
        validated_data = []
        for request in sample_network_data:
            is_valid, errors = DataValidator.validate_request_data(request)
            if is_valid:
                cleaned = DataValidator.clean_request_data(request)
                validated_data.append(cleaned)
        
        assert len(validated_data) == 3
        
        # Group by endpoints
        grouped = DataProcessor.group_requests_by_endpoint(validated_data)
        assert len(grouped) == 3  # auth, search, and data endpoints
        
        # Generate performance report
        report = NetworkAnalyzer.generate_performance_report(validated_data)
        assert report['summary']['total_requests'] == 3
        assert report['summary']['total_errors'] == 1
        assert report['summary']['overall_success_rate'] == 2/3
        
        # Check endpoint statistics
        endpoints = report['endpoints']
        assert len(endpoints) == 3
        
        # Verify patterns detection
        patterns = report['patterns']
        assert patterns['authentication_requests'] == 1
        assert patterns['search_requests'] == 1
        assert patterns['error_prone_endpoints'] == ['/api/data/failed']
    
    def test_export_functionality(self, sample_network_data):
        """Test data export in multiple formats"""
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Test HAR export
            har_file = temp_path / 'test.har'
            ExportManager.export_to_har(sample_network_data, har_file)
            assert har_file.exists()
            
            # Verify HAR content
            with open(har_file, 'r') as f:
                har_data = json.load(f)
            assert 'log' in har_data
            assert len(har_data['log']['entries']) == 3
            
            # Test performance report export
            report = NetworkAnalyzer.generate_performance_report(sample_network_data)
            report_file = temp_path / 'performance.txt'
            ExportManager.export_performance_summary(report, report_file)
            assert report_file.exists()
            
            # Verify report content
            report_content = report_file.read_text()
            assert 'CoStar Network Performance Report' in report_content
            assert 'Total Requests: 3' in report_content
            assert 'Total Errors: 1' in report_content


if __name__ == '__main__':
    # Run tests with verbose output
    pytest.main(['-v', __file__])