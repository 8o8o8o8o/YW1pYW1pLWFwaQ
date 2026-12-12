from __future__ import annotations

import enum
from typing import Any

import msgspec

from models.api import APIResponse
from models.login import Session

class CartType(enum.IntEnum):
    """Values 7-9 come from the button's data-kanshi="productDetailAddCart{N}".
    Values 1-6 are inferred from the order of the hidden span.btn-cart elements.
    """

    UNAVAILABLE = 1
    PREORDERS_CLOSED = 2
    ORDER_CLOSED_3 = 3
    ORDER_CLOSED_4 = 4
    ON_SALE_SOON = 5
    ORDER_CLOSED_6 = 6
    BACK_ORDER = 7
    PRE_ORDER = 8
    ADD_TO_CART = 9


class CartItem(msgspec.Struct):
    """Full product-detail payload."""

    scode: str
    sname: str
    thumb_url: str
    thumb_alt: str
    thumb_title: str
    thumb_agelimit: int
    releasedate: str
    price: int
    amount: int
    max_cartin_count: int
    mixed_gcode: str | None
    mixed_message: str | None
    image_on: int
    image_category: str | None
    image_name: str | None
    metaalt: str | None
    price1: int | None
    price2: int | None
    price3: int | None
    price4: int | None
    price5: int | None
    discountrate1: int | None
    discountrate2: int | None
    discountrate3: int | None
    discountrate4: int | None
    discountrate5: int | None
    end_flg: int | None = None
    disp_flg: int | None = None
    error: list[Any] | None = None
    s_sale_ptn: int | None = None
    matome_options: list["MatomeOption"] | None = None


class Total(msgspec.Struct):
    price: int
    amount: int


class CartResponse(APIResponse):
    items: list[CartItem]
    total: Total
    session: Session | None = None

# Imported last: matome.py imports from this module (circular); msgspec resolves
from models.matome import MatomeOption
