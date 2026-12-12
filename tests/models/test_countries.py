from typing import Callable, Any

import msgspec

from models.countries import CountriesResponse, Country

PATH = "api-secure/v1.0/countries/response.json"


def test_countries_response_parses(load_fixture: Callable[[str], dict[str, Any]]) -> None:
    resp = msgspec.convert(load_fixture(PATH), type=CountriesResponse)
    countries = resp.countries
    assert len(countries) == 241
    assert all(isinstance(c, Country) for c in countries)
    assert countries[0].id == "004"
    assert countries[0].name == "Afghanistan"
    assert countries[0].gst_tax_rate == 0
    assert countries[0].impossible_shipping_method == [1, 2, 3, 4, 5, 17, 20, 21, 22]
