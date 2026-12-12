from typing import Any, Callable

import msgspec
import pytest

from models.orders import OrdersResponse

FIXTURES = [
    "api-secure/v1.0/orders/validate/response.json",
]


@pytest.mark.parametrize("path", FIXTURES)
def test_order_items_parse(load_fixture: Callable[[str], dict[str, Any]], path: str) -> None:
    resp = msgspec.convert(load_fixture(path), type=OrdersResponse)
