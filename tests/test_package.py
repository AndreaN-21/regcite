"""Smoke tests: the package is installed in editable mode from the src/ layout."""

from importlib.metadata import version
from pathlib import Path

import regcite


def test_distribution_is_installed() -> None:
    assert version("regcite") == "0.1.0"


def test_import_resolves_to_src_layout() -> None:
    assert regcite.__file__ is not None
    assert Path(regcite.__file__).parent.parent.name == "src"
