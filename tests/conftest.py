"""Shared pytest fixtures for limonpy.

Fixtures defined here are injected into any test in this directory
(and subdirectories) that names them as an argument; no import needed.
"""

import pytest


@pytest.fixture
def out_dir(tmp_path):
    """Per-test scratch directory, deleted by pytest afterwards."""
    path = tmp_path / 'out'
    path.mkdir()
    return path
