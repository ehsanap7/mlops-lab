"""Helpers for testing lesson code."""

import importlib.util
import sys
from pathlib import Path
from types import ModuleType


def load_lesson_module(path: Path) -> ModuleType:
    """Import a lesson file by path, since lesson folders are not valid package names."""
    name = f"lesson_{path.parent.name}_{path.stem}".replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load lesson module from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module
