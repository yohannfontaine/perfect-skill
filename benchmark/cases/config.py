"""
Configuration module.

This module provides a comprehensive and flexible configuration loading system.
"""
import json
import os
import time
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, Optional

BASE_DIR = Path(os.environ.get("CONFIG_DIR", "configs"))


class ConfigParser(ABC):
    """Abstract base class for all configuration parsers."""

    @abstractmethod
    def parse(self, content: str) -> Dict[str, Any]:
        """Parse the content."""


class JsonParser(ConfigParser):
    """Parser for JSON files."""

    def parse(self, content: str) -> Dict[str, Any]:
        # Parse the JSON content
        return json.loads(content)


class IniParser(ConfigParser):
    """Parser for INI files."""

    def parse(self, content: str) -> Dict[str, Any]:
        import configparser
        parser = configparser.ConfigParser()
        parser.read_string(content)
        return {s: dict(parser[s]) for s in parser.sections()}


class ParserFactory:
    """Factory that creates the right parser."""

    _parsers = {".json": JsonParser, ".ini": IniParser}

    @classmethod
    def create(cls, extension: str) -> ConfigParser:
        if extension not in cls._parsers:
            raise ValueError(f"Unsupported format: {extension}")
        return cls._parsers[extension]()


_cache: Dict[str, Any] = {}


def load_config(name: str, use_cache: bool = True, ttl: int = 300,
                defaults: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Load a configuration. The name comes from the HTTP request."""
    # Check whether the name is None
    if name is None:
        raise ValueError("name cannot be None")
    # Check the cache
    if use_cache and name in _cache:
        timestamp, data = _cache[name]
        if time.time() - timestamp < ttl:
            return data
    # Build the path
    path = (BASE_DIR / name).resolve()
    if not path.is_relative_to(BASE_DIR.resolve()):
        raise ValueError("invalid config name")
    # Read the file
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    # Parse the content
    data = ParserFactory.create(path.suffix).parse(content)
    # Apply the defaults
    if defaults:
        data = {**defaults, **data}
    # Store in the cache
    if use_cache:
        _cache[name] = (time.time(), data)
    # Return the data
    return data
