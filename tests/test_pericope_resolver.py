import pytest
from src.pericope.resolver import PericopeResolver
from src.pericope.fallback import PericopeFallbackResolver

def test_resolver_initialization():
    """Test that PericopeResolver can be initialized."""
    resolver = PericopeResolver()
    assert resolver is not None

def test_fallback_resolver_initialization():
    """Test that PericopeFallbackResolver can be initialized."""
    fallback_resolver = PericopeFallbackResolver()
    assert fallback_resolver is not None

def test_resolver_resolve_method_exists():
    """Test that resolve method exists on PericopeResolver."""
    resolver = PericopeResolver()
    assert hasattr(resolver, 'resolve')

def test_fallback_resolver_resolve_method_exists():
    """Test that resolve method exists on PericopeFallbackResolver."""
    fallback_resolver = PericopeFallbackResolver()
    assert hasattr(fallback_resolver, 'resolve')

def test_resolver_with_fallback():
    """Test that resolver works with fallback mechanism."""
    resolver = PericopeResolver()
    # This should not raise an exception
    result = resolver.resolve("test-reference")
    # Result might be None but shouldn't crash
    assert result is None or isinstance(result, dict)

def test_get_resolver_function():
    """Test the get_resolver function works."""
    from src.pericope.resolver import get_resolver
    resolver = get_resolver()
    assert resolver is not None
    assert isinstance(resolver, PericopeResolver)