import msgspec

from models.api import APIResponse
from models.countries import Country


class AddressBook(msgspec.Struct, kw_only=True):
    """Contact/location fields shared by addresses and members."""
    id: int | None = None
    address_name: str | None = None
    lname: str = msgspec.field(name="add_lname")
    fname: str = msgspec.field(name="add_fname")
    zip: str = msgspec.field(name="add_zip")
    country: Country = msgspec.field(name="add_country")
    state: str = msgspec.field(name="add_state")
    city: str = msgspec.field(name="add_city")
    address: str = msgspec.field(name="add_address")
    taddress: str | None = msgspec.field(name="add_taddress")
    tel: str = msgspec.field(name="add_tel")
    tax_code: str | None = msgspec.field(name="add_tax_code", default=None)


class AddressBookResponse(APIResponse):
    address_books: list[AddressBook]
