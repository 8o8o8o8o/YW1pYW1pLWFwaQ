from typing import Callable, Any

import msgspec

from models import address_book
from models.address_book import AddressBookResponse, AddressBook

PATH = "api-secure/v1.0/address_books/response.json"


def test_countries_response_parses(load_fixture: Callable[[str], dict[str, Any]]) -> None:
    resp = msgspec.convert(load_fixture(PATH), type=AddressBookResponse)
    address_books = resp.address_books
    assert len(address_books) == 2
    assert all(isinstance(a, AddressBook) for a in address_books)
    assert address_books[0].id == 123456
    assert address_books[0].address_name == "address #1"
    assert address_books[0].lname == "lastname"
    assert address_books[0].fname == "firstname"
    assert address_books[0].zip == "12345"
    assert address_books[0].country.id == "123"
    assert address_books[0].country.name == "countryname"
    assert address_books[0].country.gst_tax_rate is None
    assert address_books[0].country.impossible_shipping_method is None
    assert address_books[0].tax_code is None
    assert address_books[0].state == "state"
    assert address_books[0].city == "city"
    assert address_books[0].address == "1234 street"
    assert address_books[0].taddress == "apt. 123"
