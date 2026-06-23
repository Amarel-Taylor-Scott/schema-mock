"""schema-mock — generate synthetic data that conforms to a JSON Schema (pure stdlib)."""

from __future__ import annotations

from .__version__ import __version__
from .generate import Generator, generate

__all__ = ["__version__", "generate", "Generator"]
