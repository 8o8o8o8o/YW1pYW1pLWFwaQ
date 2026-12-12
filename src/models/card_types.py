import msgspec

from models.api import APIResponse


class CardType(msgspec.Struct):
    id: str
    name: str


class CardTypesResponse(APIResponse):
    card_types: list[CardType]
