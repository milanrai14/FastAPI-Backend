from pydantic import BaseModel

from permissions import Permission


class User(BaseModel):

    id: int

    username: str

    email: str

    permissions: set[Permission]