"""
Fallback mechanism for local resilience in Pericope scripture resolution.
This module provides a fallback system that allows local resolution when
the primary scripture resolution fails.
"""

import os
import json
from typing import Optional, Dict, Any


class PericopeFallback:
    """Provides fallback mechanisms for scripture resolution failures."""

    def __init__(self, fallback_data_path: str = None):
        """
        Initialize the fallback mechanism.

        Args:
            fallback_data_path (str): Path to fallback data directory
        """
        self.fallback_data_path = fallback_data_path or os.path.join(
            os.path.dirname(__file__), '..', 'data', 'fallback_pericope'
        )
        self._ensure_fallback_directory()

    def _ensure_fallback_directory(self):
        """Ensure the fallback data directory exists."""
        os.makedirs(self.fallback_data_path, exist_ok=True)

    def load_fallback_data(self, key: str) -> Optional[Dict[str, Any]]:
        """
        Load fallback data for a given key.

        Args:
            key (str): The lookup key

        Returns:
            dict or None: Fallback data if found, None otherwise
        """
        try:
            file_path = os.path.join(self.fallback_data_path, f"{key}.json")
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    return json.load(f)
            return None
        except Exception:
            return None

    def save_fallback_data(self, key: str, data: Dict[str, Any]):
        """
        Save fallback data for a given key.

        Args:
            key (str): The lookup key
            data (dict): Data to save
        """
        try:
            file_path = os.path.join(self.fallback_data_path, f"{key}.json")
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception:
            # Silently fail on save errors to maintain resilience
            pass

    def resolve_with_fallback(self, primary_resolver_func, *args, **kwargs) -> Optional[Dict[str, Any]]:
        """
        Attempt resolution with fallback mechanism.

        Args:
            primary_resolver_func: Function that attempts primary resolution
            *args: Arguments for the resolver function
            **kwargs: Keyword arguments for the resolver function

        Returns:
            dict or None: Resolved data or None if all attempts fail
        """
        try:
            # Try primary resolution first
            result = primary_resolver_func(*args, **kwargs)
            if result is not None:
                return result
        except Exception:
            # Primary failed, attempt fallback
            pass

        # If primary failed, try to load from fallback data
        try:
            # Generate a key based on arguments for fallback lookup
            key = self._generate_fallback_key(args, kwargs)
            fallback_data = self.load_fallback_data(key)
            if fallback_data is not None:
                return fallback_data
        except Exception:
            # Fallback also failed, continue to next attempt
            pass

        # If we get here, both primary and fallback failed
        return None

    def _generate_fallback_key(self, args, kwargs) -> str:
        """
        Generate a consistent key for fallback data based on arguments.

        Args:
            args: Positional arguments
            kwargs: Keyword arguments

        Returns:
            str: Generated key
        """
        # Simple approach - combine all arguments into a string
        key_parts = []
        for arg in args:
            key_parts.append(str(arg))
        for k, v in kwargs.items():
            key_parts.append(f"{k}={v}")

        return "_".join(key_parts).replace("/", "_").replace("\\", "_")