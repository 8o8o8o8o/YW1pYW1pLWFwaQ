from __future__ import annotations

import os

import pytest

from amiami_api import AmiAmiAPI
from models.address_book import AddressBook
from models.api import APIResponse
from models.cart import CartType, CartItem
from models.countries import Country
from models.item import Item
from models.login import LoginResponse
from models.matome import CardType
from models.member import Member
from models.orders import OrderItem, Order

pytestmark = pytest.mark.integration


@pytest.fixture(scope="session")
def api() -> AmiAmiAPI:
    """A real AmiAmi client using the user's normal Firefox cookie jar."""
    # if os.getenv("AMIAMI_RUN_INTEGRATION") != "1":
    #     pytest.skip("set AMIAMI_RUN_INTEGRATION=1 to run live AmiAmi API tests")
    return AmiAmiAPI()


@pytest.fixture(scope="session")
def test_scode() -> str:
    return os.getenv("AMIAMI_TEST_GCODE", "FIGURE-205859")


def test_item(api: AmiAmiAPI, test_scode: str) -> None:
    resp = api.item(test_scode)
    item = resp.item
    assert isinstance(item, Item)
    assert item.gcode == test_scode
    assert item.scode


def test_cart(api: AmiAmiAPI, test_scode: str) -> None:
    """Exercise POST and PUT against a real cart, then remove the test quantity."""
    resp = api.item(test_scode)
    item = resp.item
    if item.cart_type not in [CartType.BACK_ORDER, CartType.PRE_ORDER, CartType.ADD_TO_CART]:
        pytest.skip(f"{test_scode} is not currently available to add to cart")

    resp = api.get_cart()
    cart_items = resp.items
    item_in_cart = any(i for i in cart_items if i.scode == item.scode)
    if item_in_cart:
        pytest.skip("test product is already in the cart; choose another AMIAMI_TEST_GCODE")

    added = False
    try:
        resp = api.add_to_cart(item, amount=1)
        assert isinstance(resp, APIResponse)
        added = True

        # PUT updates the quantity of the item just added.
        resp = api.edit_cart(item, amount=2)
        assert isinstance(resp, APIResponse)
    finally:
        if added:
            # AmiAmi's edit endpoint treats amount=0 as removal.
            api.edit_cart(item, amount=0)

    resp = api.get_cart()
    cart_items = resp.items
    assert all(i.scode != item.scode for i in cart_items)


def test_secure_order_flow(api: AmiAmiAPI) -> None:
    # loadinfo
    resp = api.loadinfo()
    assert isinstance(resp, APIResponse)

    # login
    email = os.getenv("AMIAMI_EMAIL")
    password = os.getenv("AMIAMI_PASSWORD")
    if not email or not password:
        pytest.skip("set AMIAMI_EMAIL and AMIAMI_PASSWORD to test login")

    resp = api.login(email, password)
    assert isinstance(resp, LoginResponse)

    # merge
    resp = api.merge()
    assert isinstance(resp, APIResponse)

    # view
    resp = api.view()
    items = resp.items
    assert isinstance(items, list)
    assert all(isinstance(item, CartItem) for item in items)

    # matome
    cart_item = items[0]
    original_option = next(o for o in cart_item.matome_options if o.selected)
    matome_resp = api.matome(cart_item.scode, int(original_option.value))

    # address_books
    resp = api.address_books()
    address_books = resp.address_books
    assert isinstance(address_books, list)
    assert all(isinstance(address_book, AddressBook) for address_book in address_books)

    resp = api.countries()
    countries = resp.countries
    assert countries
    assert all(isinstance(country, Country) for country in countries)

    # members
    resp = api.members()
    member = resp.member
    assert isinstance(member, Member)

    # card_types
    resp = api.card_types()
    card_types = resp.card_types
    assert isinstance(card_types, list)
    assert all(isinstance(value, CardType) for value in card_types)

    # validate
    resp = api.validate(
        payment_method=int(os.getenv("AMIAMI_TEST_PAYMENT_METHOD", "9")),
        shipping_method=int(os.getenv("AMIAMI_TEST_SHIPPING_METHOD", "19")),
        shipping_address_type=int(os.getenv("AMIAMI_TEST_ADDRESS_TYPE", "2")),
        orders=matome_resp.orders,
        direction_id=int(os.getenv("AMIAMI_TEST_DIRECTION_ID", "502641205")),
    )
    orders = resp.orders
    assert isinstance(orders, list)
    assert all(isinstance(order, Order) for order in orders)

    # DANGEROUS, untested
    # resp = api.orders()
    # assert(isinstance(resp, APIResponse))
