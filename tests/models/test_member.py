from typing import Callable, Any

import msgspec
import pytest

from models.member import MemberResponse

PATH = "api-secure/v1.0/members/response.json"


@pytest.fixture
def data(load_fixture: Callable[[str], dict[str, Any]]) -> dict[str, Any]:
    return load_fixture(PATH)["member"]


def test_member_response_parses(load_fixture: Callable[[str], dict[str, Any]]) -> None:
    resp = msgspec.convert(load_fixture(PATH), type=MemberResponse)
    member = resp.member
    assert member.email == "username@email.com"
    assert [member.lname, member.fname] == ["lastname", "firstname"]
    assert [member.country.id, member.country.name] == ["000", "countryname"]
    assert member.tax_code is None
    assert member.zip == "12345"
    assert member.state == "state"
    assert member.city == "city"
    assert member.address == "1234 st."
    assert member.taddress is None
    assert member.tel == "1234567890"
    assert member.sex is None
    assert member.birth is None
    assert member.image_adult_accept == 0
    assert member.auto_matome == 1
    assert member.gmo_card_seq is None
    assert member.rank == 1
    assert member.usr_memo is None
    assert member.blacklist_lv == 0
    assert member.blacklist_limit_start  is None
    assert member.blacklist_limit_end  is None
    assert member.blacklist_limit_msg  is None
    assert member.prcr_start_datetime is None
    assert member.prcr_disp_button == 0
    assert member.prcr_perfomed == 0
    assert member.prcr_message is None
