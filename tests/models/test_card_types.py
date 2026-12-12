from typing import Callable, Any

import msgspec

from models.card_types import CardTypesResponse

PATH = "api-secure/v1.0/card_types/response.json"


def test_card_types_response_parses(load_fixture: Callable[[str], dict[str, Any]]) -> None:
    resp = msgspec.convert(load_fixture(PATH), type=CardTypesResponse)
    card_types = resp.card_types
    assert [c.name for c in card_types] == ["VISA", "MasterCard", "American Express", "Diners Club", "JCB"]
    assert [c.id for c in card_types] == ["1", "2", "3", "4", "5"]
