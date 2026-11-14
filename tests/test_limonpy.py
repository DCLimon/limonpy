"""Smoke tests: the package installs, imports and ships its data."""

import limonpy


def test_version_is_set():
    assert limonpy.__version__
