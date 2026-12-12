from typing import Any

import msgspec


class APIResponse(msgspec.Struct):
    RSuccess: bool
    RValue: dict[str, Any] | None
    RMessage: str
