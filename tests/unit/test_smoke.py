"""Week 0 smoke tests: the package and its layers import cleanly."""

import importlib

import pytest

import tantalus

SUBPACKAGES = [
    "domain",
    "ingest",
    "estimate",
    "optimize",
    "simulate",
    "analytics",
    "services",
    "app",
]


def test_version_is_set() -> None:
    assert tantalus.__version__


@pytest.mark.parametrize("name", SUBPACKAGES)
def test_subpackage_imports(name: str) -> None:
    importlib.import_module(f"tantalus.{name}")
