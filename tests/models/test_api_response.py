from typing import Callable, Any

import msgspec
import pytest

from models.api import APIResponse

SUCCESS_FIXTURES = [
    "api-secure/v1.0/loadinfo/response.json",
    "api-secure/v1.0/merge/response.json",
    "api/v1.0/cart/get_response.json",
    "api/v1.0/cart/post_response.json",
    "api/v1.0/cart/put_response.json",
    "api-secure/v1.0/login/response.json",
]


@pytest.mark.parametrize("path", SUCCESS_FIXTURES)
def test_success_envelope(load_fixture: Callable[[str], Any], path: str) -> None:
    resp = msgspec.convert(load_fixture(path), type=APIResponse)
    assert resp.RSuccess is True
    assert resp.RValue is None
    assert resp.RMessage in ("OK", "1")
    assert isinstance(resp.RMessage, str)

@pytest.mark.parametrize(
    "path, error_message",
    [
        ("errors/invalid_access.json", "Invalid access."),
        ("errors/invalid_request.json", "Invalid Request\r\n21\r\n"),
    ],
)
def test_error_envelope(load_fixture: Callable[[str], Any], path: str, error_message: str) -> None:
    resp = msgspec.convert(load_fixture(path), type=APIResponse)
    assert resp.RSuccess is False
    assert resp.RMessage == error_message
    assert isinstance(resp.RValue, dict)

