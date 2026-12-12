from __future__ import annotations

import msgspec

from models.api import APIResponse


class Order(msgspec.Struct):
    order_type: int
    display_order: int
    items: list[MatomeItem]
    point_return: int | None
    subtotal: int
    carriage: int | None
    discount_carriage: int
    adj: int
    yahoo_p_service: int
    rakuten_p_service: int
    gst_cost: int
    point_earned: int
    point_input: int
    total: int
    etc: int | None = None


from models.matome import MatomeOption, MatomeItem


class OrderItem(MatomeItem, kw_only=True):
    """Item as it appears in the cart."""

    s_sale_ptn: int
    matome_options: list[MatomeOption]


class OrdersResponse(APIResponse):
    orders: list[Order]
