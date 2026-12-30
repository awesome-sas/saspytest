"""
Shared fixtures and configuration for unit tests.
"""

from unittest.mock import MagicMock

import pytest


@pytest.fixture
def mock_sas():
    """Create a mocked SAS session object for unit testing."""
    sas = MagicMock()
    return sas
