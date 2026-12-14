from fastapi import APIRouter
from db.config import SessionDep
from product.schemas import ProdcutBase, ProductRead
from product.services import create_product

router = APIRouter(prefix="/products", tags=["Product"])

@router.post("/create", response_model=ProductRead)
async def product_create(session: SessionDep, product: ProdcutBase):
    return await create_product(session, product)