"""Enforce the architectural rules of README §6 by static import analysis.

Rule 1: the functional core (estimate, optimize, simulate, analytics) imports no
        database, network or UI code.
Rule 2: dependencies point one way, app -> services -> core. The core never imports
        from app or services, and services never import from app.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

import tantalus

PACKAGE_ROOT = Path(tantalus.__file__).parent

CORE_PACKAGES = ("estimate", "optimize", "simulate", "analytics")

# Anything that does I/O (database, network, files via ingest) or UI.
CORE_FORBIDDEN = (
    "sqlite3",
    "sqlalchemy",
    "sqlmodel",
    "streamlit",
    "httpx",
    "requests",
    "urllib.request",
    "plotly",
    "tantalus.db",
    "tantalus.ingest",
    "tantalus.services",
    "tantalus.app",
)

SERVICES_FORBIDDEN = ("streamlit", "tantalus.app")


def imported_modules(source: str, package: str) -> set[str]:
    """Absolute names of the modules imported by ``source``.

    ``package`` is the dotted package containing the file, used to resolve
    relative imports (``from ..db import x`` inside ``tantalus.optimize``).
    """
    modules: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            modules.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                parts = package.split(".")
                base = ".".join(parts[: len(parts) - (node.level - 1)])
                modules.add(f"{base}.{node.module}" if node.module else base)
            elif node.module:
                modules.add(node.module)
    return modules


def is_forbidden(module: str, forbidden: tuple[str, ...]) -> bool:
    return any(module == f or module.startswith(f + ".") for f in forbidden)


def violations(subpackage: str, forbidden: tuple[str, ...]) -> list[str]:
    found = []
    for path in sorted((PACKAGE_ROOT / subpackage).rglob("*.py")):
        rel = path.relative_to(PACKAGE_ROOT.parent)
        package = ".".join(rel.parent.parts)
        for module in imported_modules(path.read_text(encoding="utf-8"), package):
            if is_forbidden(module, forbidden):
                found.append(f"{rel.as_posix()} imports {module}")
    return found


@pytest.mark.parametrize("subpackage", CORE_PACKAGES)
def test_core_is_free_of_io_and_ui(subpackage: str) -> None:
    assert (PACKAGE_ROOT / subpackage).is_dir(), f"missing core package {subpackage}"
    assert violations(subpackage, CORE_FORBIDDEN) == []


def test_services_do_not_depend_on_app() -> None:
    assert violations("services", SERVICES_FORBIDDEN) == []


def test_scanner_resolves_absolute_and_relative_imports() -> None:
    """Guard against the scanner silently passing everything."""
    source = "import streamlit as st\nfrom ..db import engine\nfrom . import model\nimport numpy\n"
    found = imported_modules(source, "tantalus.optimize")
    assert found == {"streamlit", "tantalus.db", "tantalus.optimize", "numpy"}
    assert sorted(m for m in found if is_forbidden(m, CORE_FORBIDDEN)) == [
        "streamlit",
        "tantalus.db",
    ]
