from pydantic import BaseModel, Field, field_validator
from typing import Optional
from decimal import Decimal

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255, description="Product name")
    description: Optional[str] = Field(None, max_length=1000, description="Product description")
    price: Decimal = Field(..., gt=0, description="Product price")
    category: str = Field(..., min_length=1, max_length=100, description="Product category")
    stock_quantity: int = Field(..., ge=0, description="Stock quantity")
    image_url: Optional[str] = Field(None, max_length=500, description="Product image URL")

    @field_validator('price')
    @classmethod
    def validate_price(cls, v):
        if v <= 0:
            raise ValueError('Price must be greater than 0')
        return v

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True

