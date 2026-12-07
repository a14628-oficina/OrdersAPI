from pydantic import BaseModel
from typing import Optional

class Userschema(BaseModel):
    name: str
    email: str
    password: str
    active:Optional[bool]
    admin: Optional[bool]


    # Conectar este schema à base de dados

    class config:
        from_attributes = True


class OrdersSchemas(BaseModel):
    user_id: int

    class config:
            from_attributes = True


