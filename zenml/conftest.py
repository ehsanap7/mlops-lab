"""Test setup shared by every ZenML lesson."""

import os
import tempfile

import pytest


def pytest_configure(config: pytest.Config) -> None:
    """Point ZenML at a throwaway local store, so tests never touch my real ZenML setup."""
    os.environ["ZENML_CONFIG_PATH"] = tempfile.mkdtemp(prefix="zenml-tests-")
    os.environ["ZENML_ANALYTICS_OPT_IN"] = "false"
    os.environ["OBJC_DISABLE_INITIALIZE_FORK_SAFETY"] = "YES"
