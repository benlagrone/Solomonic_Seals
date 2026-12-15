import pytest
from src.pericope.fallback import FallbackResolver


def test_fallback_resolver_initialization():
    """Test that FallbackResolver can be initialized."""
    resolver = FallbackResolver()
    assert resolver is not None


def test_fallback_resolver_resolve():
    """Test fallback resolution logic."""
    resolver = FallbackResolver()

    # Test basic resolution - should return the input query as resolved
    result = resolver.resolve({"query": "test query", "context": {"context": "test"}})
    assert result is not None
    assert "query" in result


def test_fallback_resolver_with_empty_query():
    """Test fallback with empty query."""
    resolver = FallbackResolver()
    result = resolver.resolve({"query": "", "context": {"context": "test"}})
    assert result is not None


if __name__ == "__main__":
    pytest.main([__file__])