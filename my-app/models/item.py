from typing import Union, Optional
from pydantic import BaseModel

class Item(BaseModel):
    id: int
    name: str
    price: Optional[float] = None
    is_offer: Union[bool, None] = None