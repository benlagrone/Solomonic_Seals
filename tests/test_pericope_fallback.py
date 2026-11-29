import os
import tempfile
import pytest
from unittest.mock import patch, MagicMock

# Import the modules we're testing
from src.pericope.fallback import PericopeFallback


def test_fallback_initialization():
    """Test that fallback mechanism initializes correctly."""
    fallback = PericopeFallback()

    # Should have a default path
    assert fallback.fallback_data_path is not None

    # Test with custom path
    custom_path = "/tmp/test_fallback"
    fallback_custom = PericopeFallback(custom_path)
    assert fallback_custom.fallback_data_path == custom_path


def test_ensure_fallback_directory():
    """Test that fallback directory is created."""
    with tempfile.TemporaryDirectory() as tmpdir:
        fallback = PericopeFallback(tmpdir)
        fallback._ensure_fallback_directory()
        # Directory should exist
        assert os.path.exists(tmpdir)


def test_save_and_load_fallback_data():
    """Test saving and loading fallback data."""
    with tempfile.TemporaryDirectory() as tmpdir:
        fallback = PericopeFallback(tmpdir)

        # Test saving data
        test_data = {"key": "value", "number": 42}
        fallback.save_fallback_data("test_key", test_data)

        # Test loading data
        loaded_data = fallback.load_fallback_data("test_key")
        assert loaded_data == test_data

        # Test loading non-existent data
        assert fallback.load_fallback_data("non_existent") is None


def test_resolve_with_fallback_success():
    """Test successful resolution with fallback."""
    with tempfile.TemporaryDirectory() as tmpdir:
        fallback = PericopeFallback(tmpdir)

        # Mock a successful primary resolver function
        def mock_resolver(*args, **kwargs):
            return {"result": "success", "data": "primary"}

        # Should work without issues
        result = fallback.resolve_with_fallback(mock_resolver)
        assert result == {"result": "success", "data": "primary"}


def test_resolve_with_fallback_fallback_used():
    """Test that fallback is used when primary fails."""
    with tempfile.TemporaryDirectory() as tmpdir:
        fallback = PericopeFallback(tmpdir)

        # Save some fallback data
        fallback_data = {"result": "fallback", "data": "from_file"}
        fallback.save_fallback_data("test_key", fallback_data)

        # Mock a failing primary resolver function
        def mock_resolver(*args, **kwargs):
            raise Exception("Primary failed")

        # Should return fallback data
        result = fallback.resolve_with_fallback(mock_resolver, "test_key")
        assert result == fallback_data


def test_resolve_with_fallback_both_fail():
    """Test when both primary and fallback fail."""
    with tempfile.TemporaryDirectory() as tmpdir:
        fallback = PericopeFallback(tmpdir)

        # Mock a failing primary resolver function
        def mock_resolver(*args, **kwargs):
            raise Exception("Primary failed")

        # Should return None when both fail
        result = fallback.resolve_with_fallback(mock_resolver)
        assert result is None


def test_generate_fallback_key():
    """Test fallback key generation."""
    fallback = PericopeFallback()

    # Test with simple arguments
    key = fallback._generate_fallback_key(("arg1", "arg2"), {"kwarg1": "value1"})
    assert isinstance(key, str)
    assert len(key) > 0

    # Test with special characters
    key = fallback._generate_fallback_key(("/path/to/file",), {})
    assert "file" in key