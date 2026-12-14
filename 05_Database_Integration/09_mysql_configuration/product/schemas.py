from pydantic import BaseModel
from datetime import datetime

class ProdcutBase(BaseModel): 
    title: str 

class ProductRead(ProdcutBase): 
    id: int
    created_at: datetime
    model_config={
        "from_attributes": True
    }