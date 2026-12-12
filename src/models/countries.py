import msgspec

from models.api import APIResponse


class Country(msgspec.Struct):
    id: str
    name: str
    gst_tax_rate: float | None = None
    impossible_shipping_method: list[int] | None = None


class CountriesResponse(APIResponse):
    countries: list[Country]
