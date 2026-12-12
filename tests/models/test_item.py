from typing import Callable, Any

import msgspec
import pytest

from models.item import ItemResponse

FIXTURES = [
    "api/v1.0/item/response/item_in_stock.json",
    "api/v1.0/item/response/item_preorder.json",
    "api/v1.0/item/response/item_preowned.json",
    "api/v1.0/item/response/item_provisional.json",
]


@pytest.mark.parametrize("path", FIXTURES)
def test_item_response_parses(load_fixture: Callable[[str], dict[str, Any]], path: str) -> None:
    resp = msgspec.convert(load_fixture(path), type=ItemResponse)
