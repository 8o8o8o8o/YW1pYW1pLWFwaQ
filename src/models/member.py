import msgspec

from models.address_book import AddressBook, Country
from models.api import APIResponse


class Member(AddressBook, kw_only=True):
    """Account info from the members endpoint; contact fields come from AddressBase."""

    sex: str | None
    birth: str | None
    image_adult_accept: int
    auto_matome: int
    gmo_card_seq: int | None
    point: int
    rank: int
    usr_memo: str | None
    blacklist_lv: int
    blacklist_limit_start: str | None
    blacklist_limit_end: str | None
    blacklist_limit_msg: str | None
    prcr_start_datetime: str | None
    prcr_disp_button: int
    prcr_perfomed: int  # spelling matches the API
    prcr_message: str | None
    email: str | None

    # AddressBook
    lname: str = msgspec.field(name="lname")
    fname: str = msgspec.field(name="fname")
    zip: str = msgspec.field(name="zip")
    country: Country = msgspec.field(name="country")
    state: str = msgspec.field(name="state")
    city: str = msgspec.field(name="city")
    address: str = msgspec.field(name="address")
    taddress: str | None = msgspec.field(name="taddress")
    tel: str = msgspec.field(name="tel")
    tax_code: str | None = msgspec.field(name="tax_code", default=None)


class MemberResponse(APIResponse):
    member: Member
