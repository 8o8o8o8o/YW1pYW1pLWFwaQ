import datetime
import http
from collections.abc import Iterable
from http.cookiejar import CookieJar, Cookie
from typing import Any, Literal

import browsercookie
import msgspec
from curl_cffi import Session
from pyrate_limiter import Limiter, Duration, Rate

from models.address_book import AddressBookResponse
from models.api import APIResponse
from models.card_types import CardTypesResponse
from models.cart import CartResponse, CartItem
from models.countries import CountriesResponse
from models.item import ItemResponse
from models.login import LoginResponse
from models.matome import MatomeResponse
from models.member import MemberResponse
from models.orders import OrdersResponse, Order


def create_cookie(name: str, value: str, **kwargs: Any) -> Cookie:
    """Make a cookie from underspecified parameters.

    By default, the pair of `name` and `value` will be set for the domain ''
    and sent on every request (this is sometimes called a "supercookie").
    """
    result: dict[str, Any] = {
        "version": 0,
        "name": name,
        "value": value,
        "port": None,
        "domain": "",
        "path": "/",
        "secure": False,
        "expires": None,
        "discard": True,
        "comment": None,
        "comment_url": None,
        "rest": {"HttpOnly": None},
        "rfc2109": False,
    }

    badargs = set(kwargs) - set(result)
    if badargs:
        raise TypeError(
            f"create_cookie() got unexpected keyword arguments: {list(badargs)}"
        )

    result.update(kwargs)
    result["port_specified"] = bool(result["port"])
    result["domain_specified"] = bool(result["domain"])
    result["domain_initial_dot"] = result["domain"].startswith(".")
    result["path_specified"] = bool(result["path"])

    return http.cookiejar.Cookie(**result)


class AmiAmiAPI:
    root = "https://api.amiami.com/api"
    secure_root = "https://api-secure.amiami.com/api"

    limiter: Limiter = Limiter(Rate(3, Duration.SECOND))

    profile = "chrome"
    lang = "eng"

    def __init__(self):
        session = Session(impersonate=self.profile)
        session.cookies.update(browsercookie.firefox())
        session.headers.update({"x-user-key": "amiami_dev"})
        self.session = session

    def _call(
            self,
            method: Literal["GET", "POST", "PUT"],
            url: str,
            params: dict[str, Any] | None = None,
            payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        resp = self.session.request(method, url, params=params, json=payload)
        data = resp.json()

        api_resp = msgspec.convert(data, type=APIResponse)
        if not api_resp.RSuccess:
            raise Exception(f"API error {api_resp.RValue}: {api_resp.RMessage}")

        return data

    def _get_ransu(self):
        return self.session.cookies.get("ransu", domain=".amiami.com")

    def item(self, gcode: str) -> ItemResponse:
        url: str = f"{self.root}/v1.0/item"
        data: dict[str, Any] = self._call("GET", url, params={
            "lang": self.lang,
            "gcode": gcode,
            "ransu": self._get_ransu(),
        })
        return msgspec.convert(data, type=ItemResponse)

    def get_cart(self) -> CartResponse:
        url: str = f"{self.root}/v1.0/cart"
        data: dict[str, Any] = self._call("GET", url, params={
            "ransu": self._get_ransu(),
            "lang": self.lang,
        })
        return msgspec.convert(data, type=CartResponse)

    def add_to_cart(self, item: CartItem, amount: int) -> APIResponse:
        url: str = f"{self.root}/v1.0/cart"
        data: dict[str, Any] = self._call("POST", url, payload={
            "lang": self.lang,
            "mcode": None,
            "ransu": self._get_ransu(),
            "age_confirm": None,
            "scode": item.scode,
            "amount": amount,
            "eparams": [
                item.scode,
                item.sname,
                1,
            ]
        })
        return msgspec.convert(data, type=APIResponse)

    # Instead of adding, changes quantity (e.g. 0 is none, 2 is 2 items, no addition)
    # Seems to only work after an item is added to cart
    def edit_cart(self, item: CartItem, amount: int) -> APIResponse:
        url: str = f"{self.root}/v1.0/cart"
        data: dict[str, Any] = self._call("PUT", url, payload={
            "lang": self.lang,
            "mcode": None,
            "ransu": self._get_ransu(),
            "age_confirm": None,
            "scode": item.scode,
            "amount": amount,
            "eparams": [
                None,
                item.sname,
                1,
            ]
        })
        return msgspec.convert(data, type=APIResponse)

    def loadinfo(self) -> APIResponse:
        url: str = f"{self.root}/v1.0/cart"
        data = self._call("GET", url)
        return msgspec.convert(data, type=APIResponse)

    def login(self, email: str, password: str) -> LoginResponse:
        url: str = f"{self.secure_root}/v1.0/login"
        data: dict[str, Any] = self._call("POST", url, payload={
            "lang": "eng",
            "email": email,
            "password": password,
            "c_ransu": self._get_ransu(),
        })
        resp = msgspec.convert(data, type=LoginResponse)
        common_vars = {
            "domain": ".amiami.com",
            "path": "/",
            "secure": True,
            "expires": (datetime.datetime.now() + datetime.timedelta(days=1)).timestamp(),
            "version": 0,
        }
        cookies = {
            "mcode": resp.session.mcode,
            "ransu": resp.session.ransu,
            "secure_max_direction_id": resp.login.direction_id,
        }
        jar = CookieJar()
        for name, value in cookies.items():
            jar.set_cookie(create_cookie(name=name, value=str(value), **common_vars))
        self.session.cookies.update(jar)
        self.session.headers.update({"X-Authorization": f"bearer {resp.login.token}"})
        return resp

    def merge(self) -> APIResponse:
        url: str = f"{self.secure_root}/v1.0/cart/merge"
        data = self._call("POST", url, params={
            "lang": "eng",
            "c_ransu": self._get_ransu(),
        })
        return msgspec.convert(data, type=APIResponse)

    def view(self) -> CartResponse:
        url: str = f"{self.secure_root}/v1.0/cart/view"
        data: dict[str, Any] = self._call("GET", url, params={
            "lang": "eng",
            "age_confirm": False,
        })
        return msgspec.convert(data, type=CartResponse)

    def matome(self, scode: str, matome: int) -> MatomeResponse:
        url: str = f"{self.secure_root}/v1.0/cart/matome"
        data: dict[str, Any] = self._call("PUT", url, payload={
            "lang": "eng",
            "s_matome": [{"scode": scode, "matome": f"{matome}"}]
        })
        return msgspec.convert(data, type=MatomeResponse)

    def address_books(self) -> AddressBookResponse:
        url: str = f"{self.secure_root}/v1.0/address_books"
        data: dict[str, Any] = self._call("GET", url, params={
            "lang": "eng",
        })
        return msgspec.convert(data, type=AddressBookResponse)

    def countries(self) -> CountriesResponse:
        url: str = f"{self.secure_root}/v1.0/countries"
        data: dict[str, Any] = self._call("GET", url, params={
            "lang": "eng",
        })
        return msgspec.convert(data, type=CountriesResponse)

    def members(self) -> MemberResponse:
        url: str = f"{self.secure_root}/v1.0/members"
        data: dict[str, Any] = self._call("GET", url, params={
            "lang": "eng",
        })
        return msgspec.convert(data, type=MemberResponse)

    def card_types(self) -> CardTypesResponse:
        url: str = f"{self.secure_root}/v1.0/card_types"
        data: dict[str, Any] = self._call("GET", url, params={
            "lang": "eng",
        })
        return msgspec.convert(data, type=CardTypesResponse)

    def validate(
            self,
            payment_method: int,
            shipping_method: int,
            shipping_address_type: int,
            orders: Iterable[Order],
            direction_id: int
    ) -> OrdersResponse:
        url: str = f"{self.secure_root}/v1.0/orders/validate"
        data: dict[str, Any] = self._call("POST", url, payload={
            "lang": "eng",
            "payment_method": payment_method,
            "shipping_method": shipping_method,
            "shipping_address_type": shipping_address_type,
            "orders": [{
                "display_order": order.display_order,
                "point_input": order.point_input,
            } for order in orders],
            "direction_id": direction_id,
        })
        return msgspec.convert(data, type=OrdersResponse)

    # TODO api for confirming orders, haven't tested
    def orders(self) -> OrdersResponse:
        url: str = f"{self.secure_root}/v1.0/orders"
        data: dict[str, Any] = self._call("GET", url)
        return msgspec.convert(data, type=OrdersResponse)
