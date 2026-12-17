"""Shared helpers for the ZenML lessons."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__: str = version("zenml-lab")
except PackageNotFoundError:
    __version__ = "0.0.0+unknown"

__all__ = ["__version__"]
