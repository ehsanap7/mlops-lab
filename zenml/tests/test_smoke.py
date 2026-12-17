"""Smoke tests for the zenml-lab package."""

import zenml_lab


def test_package_exposes_installed_version() -> None:
    """The package reports the version from its installed metadata."""
    assert zenml_lab.__version__ == "0.1.0"
