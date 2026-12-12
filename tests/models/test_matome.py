from typing import Any, Callable

import msgspec

from models.matome import MatomeResponse

PATH = "api-secure/v1.0/cart/matome/response.json"


def test_matome_response_parses(load_fixture: Callable[[str], dict[str, Any]]) -> None:
    resp = msgspec.convert(load_fixture(PATH), type=MatomeResponse)
