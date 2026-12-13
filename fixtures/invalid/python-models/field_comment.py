from pydantic import BaseModel


class User(BaseModel):
    # The display name.
    name: str
