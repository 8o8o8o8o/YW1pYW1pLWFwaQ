from typing import Callable, Any

import msgspec
import pytest

from models.cart import CartResponse

FIXTURES = [
    "api/v1.0/cart/get_response.json",
    "api/v1.0/cart/post_response.json",
    "api/v1.0/cart/put_response.json",
    "api-secure/v1.0/cart/view/response.json",
]


@pytest.mark.parametrize("path", FIXTURES)
def test_cart_response_parses(load_fixture: Callable[[str], dict[str, Any]], path: str) -> None:
    resp = msgspec.convert(load_fixture(path), type=CartResponse)
