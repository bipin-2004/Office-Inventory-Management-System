from pydantic import BaseModel


class ProductCreate(BaseModel):
    name: str
    category: str
    price: float
    quantity: int
    supplier: str


class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True