from __future__ import annotations

import os

import pytest

from amiami_api import AmiAmiAPI


@pytest.fixture(scope="session")
def api() -> AmiAmiAPI:
    """A real AmiAmi client using the user's normal Firefox cookie jar."""
    if os.getenv("AMIAMI_RUN_INTEGRATION") != "1":
        pytest.skip("set AMIAMI_RUN_INTEGRATION=1 to run live AmiAmi API tests")
    return AmiAmiAPI()


@pytest.fixture(scope="session")
def test_gcode() -> str:
    return os.getenv("AMIAMI_TEST_GCODE", "FIGURE-210225")
