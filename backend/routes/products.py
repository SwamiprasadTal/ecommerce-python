from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from database import get_db
from database import Product as ProductDB
from models import ProductCreate, ProductUpdate, ProductResponse
from typing import List

router = APIRouter()

@router.get("/", response_model=List[ProductResponse])
async def get_all_products(db: Session = Depends(get_db)):
    """Get all products"""
    products = db.query(ProductDB).all()
    return products

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get product by ID"""
    product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=ProductResponse, status_code=201)
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    """Create a new product"""
    db_product = ProductDB(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    """Update a product"""
    db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    for key, value in product.model_dump().items():
        setattr(db_product, key, value)
    
    db.commit()
    db.refresh(db_product)
    return db_product

@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Delete a product"""
    db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(db_product)
    db.commit()
    return None

@router.get("/search", response_model=List[ProductResponse])
async def search_products(
    query: str = Query(..., description="Search query"),
    db: Session = Depends(get_db)
):
    """Search products by name, description, or category"""
    search_term = f"%{query}%"
    products = db.query(ProductDB).filter(
        or_(
            ProductDB.name.ilike(search_term),
            ProductDB.description.ilike(search_term),
            ProductDB.category.ilike(search_term)
        )
    ).all()
    return products

