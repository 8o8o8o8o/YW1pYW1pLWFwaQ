from typing import Callable, Any

import msgspec

from models.login import LoginResponse

PATH = "api-secure/v1.0/login/response.json"


def test_login_response_parses(load_fixture: Callable[[str], dict[str, Any]]) -> None:
    resp = msgspec.convert(load_fixture(PATH), type=LoginResponse)
    login = resp.login
    assert login.token == "abcdefghijklABCDEFGHIJKL12354678/vabcdABCD1234/IA1Bc+abcdefgBCDEFG1234567/MWp/abcdefghiABCDEFGHI123546789="
    assert login.direction_id == 1234567890
    session = resp.session
    assert session.mcode == "1234567890"
    assert session.ransu == "abcdefghijklABCDEFGHIJKL12354678"
