import json
from pathlib import Path
from typing import Any, Callable

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def load_fixture() -> Callable[[str], Any]:
    """Load a JSON fixture by path relative to tests/fixtures, e.g. 'api/v1.0/item/response.json'."""
    return lambda relpath: json.loads((FIXTURES / relpath).read_text(encoding="utf-8"))
