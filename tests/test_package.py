"""Tests for the qrez package scaffold.

These cover exactly what exists today: the package imports cleanly and
exposes a well-formed version string. Functional tests are added alongside
each feature, never after.
"""

import re

import qrez


def test_import():
    assert qrez is not None


def test_version_present():
    assert hasattr(qrez, "__version__")


def test_version_is_semver():
    assert re.fullmatch(r"\d+\.\d+\.\d+", qrez.__version__)


def test_all_exports_exist():
    for name in qrez.__all__:
        assert hasattr(qrez, name)
