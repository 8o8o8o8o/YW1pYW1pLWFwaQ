from __future__ import annotations

import msgspec

from models.api import APIResponse
from models.card_types import CardType


class MatomeOption(msgspec.Struct):
    value: str
    title: str
    selected: str | None = None


from models.cart import CartItem


class MatomeItem(CartItem, kw_only=True):
    """Item as returned by the matome endpoint."""

    matome: str
    old_d_no: str | None
    stock_flg: str | None = None


class PaymentMethod(msgspec.Struct):
    id: str
    name: str


class ShippingMethod(msgspec.Struct):
    id: str
    name: str


class SendTime(msgspec.Struct):
    id: str
    name: str


class SendDay(msgspec.Struct):
    id: str
    name: str


from models.orders import Order


class MatomeResponse(APIResponse):
    orders: list[Order]
    payment_methods: list[PaymentMethod]
    card_types: list[CardType]
    shipping_methods: list[ShippingMethod]
    send_times: list[SendTime]
    send_days: list[SendDay]
    lead_time_max: int
