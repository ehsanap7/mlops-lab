"""Checks that ZenML is installed and importable."""

from importlib.metadata import version

import zenml

MINIMUM_VERSION = (0, 99)


def test_zenml_is_importable() -> None:
    """ZenML imports and reports a version."""
    assert zenml.__version__


def test_installed_version_meets_minimum() -> None:
    """The installed ZenML is at least the version this lesson was written for."""
    major, minor = (int(part) for part in version("zenml").split(".")[:2])
    assert (major, minor) >= MINIMUM_VERSION
