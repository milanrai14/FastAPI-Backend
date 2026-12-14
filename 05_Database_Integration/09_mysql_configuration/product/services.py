from product.models import Product
from product.schemas import ProdcutBase
from sqlalchemy.ext.asyncio import AsyncSession

async def create_product(session: AsyncSession, product: ProdcutBase):
    new_product = Product(title=product.title)
    session.add(new_product)
    await session.commit()
    await session.refresh(new_product)
    return new_product