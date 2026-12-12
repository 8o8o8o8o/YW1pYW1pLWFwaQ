from __future__ import annotations

import msgspec

from models.api import APIResponse
from models.cart import CartType


class Item(msgspec.Struct):
    """Fields shared by the product-detail and cart-item payloads."""
    gcode: str
    scode: str
    gname: str
    sname: str
    gname_sub: str
    sname_simple: str
    sname_simple_j: str
    main_image_url: str
    main_image_alt: str
    main_image_title: str
    image_comment: str
    list_price: int
    c_price_taxed: int
    price: int
    point: int
    salestatus: str
    releasedate: str
    period_from: str | None
    period_to: str | None
    cart_type: CartType
    include_instock_only_flg: int
    remarks: str
    size_info: str | None
    watch_list_available: int
    jancode: str | None
    maker_name: str
    modeler: str
    modelergroup: str
    spec: str
    memo: str
    copyright: str
    saleitem: int
    condition_flg: int
    preorderitem: int
    backorderitem: int
    store_bonus: int
    amiami_limited: int
    instock_flg: int
    order_closed_flg: int
    preown_attention: int
    producttypeattention: int
    agelimit: int
    customs_warning_flg: int
    preorderattention: str
    preorder_bonus_flg: int
    domesticitem: int
    metadescription: str
    metawords: str
    releasechange_text: str
    cate1: list[int] | None
    cate2: list[int] | None
    cate3: list[int] | None
    cate4: list[int] | None
    cate5: list[int] | None
    cate6: list[int] | None
    cate7: list[int] | None
    salestalk: str
    buy_flg: int
    buy_price: int
    buy_remarks: str | None
    end_flg: int
    disp_flg: int
    onsale_flg: int
    handling_store: str | None
    salestatus_detail: str
    stock: int
    newitem: int
    saletopitem: int
    resale_flg: int
    preowned_sale_flg: int
    big_title_flg: int
    soldout_flg: int
    inc_txt1: int
    inc_txt2: int
    inc_txt3: int
    inc_txt4: int
    inc_txt5: int
    inc_txt6: int
    inc_txt7: int
    inc_txt8: int
    inc_txt9: int
    inc_txt10: int
    image_on: int
    image_name: str
    metaalt: str
    image_reviewnumber: int
    image_reviewcategory: str | None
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
    sizew: str
    colorw: str
    thumb_url: str
    thumb_alt: str
    thumb_title: str
    thumb_agelimit: int
    movie: str


class Image(msgspec.Struct):
    image_url: str
    thumb_url: str
    alt: str
    title: str


class RelatedItems(msgspec.Struct):
    gcode: str
    gname: str
    thumb_url: str
    thumb_alt: str
    thumb_title: str
    thumb_agelimit: int


class OtherItem(msgspec.Struct):
    scode: str
    icon_type: int
    price: int
    condition: str


class Makers(msgspec.Struct):
    id: int
    name: str


class Title(msgspec.Struct):
    id: int
    name: str


class CharacterName(msgspec.Struct):
    id: int
    name: str


class Embedded(msgspec.Struct):
    review_images: list[Image]
    bonus_images: list[Image]  # TODO: guess
    related_items: list[RelatedItems]
    other_items: list[OtherItem]
    makers: list[Makers]
    series_titles: list[Title] | None
    original_titles: list[Title]
    character_names: list[CharacterName]


class ItemResponse(APIResponse):
    item: Item
    _embedded: Embedded
