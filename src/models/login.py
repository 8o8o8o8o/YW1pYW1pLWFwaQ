import msgspec

from models.api import APIResponse


class Login(msgspec.Struct):
    token: str
    direction_id: int


class Session(msgspec.Struct):
    ransu: str
    mcode: str | None = None


class LoginResponse(APIResponse):
    login: Login
    session: Session
