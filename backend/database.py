from sqlalchemy import create_engine, Column, Integer, String, Numeric, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/ecommerce_db"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    price = Column(Numeric(10, 2), nullable=False)
    category = Column(String(100), nullable=False)
    stock_quantity = Column(Integer, nullable=False)
    image_url = Column(String(500))

async def init_db():
    """Initialize database with sample data if empty"""
    db = SessionLocal()
    try:
        count = db.query(Product).count()
        if count == 0:
            sample_products = [
                Product(
                    name="Laptop Pro 15",
                    description="High-performance laptop with 16GB RAM and 512GB SSD",
                    price=1299.99,
                    category="Electronics",
                    stock_quantity=25,
                    image_url="https://images.unsplash.com/photo-1496181133206-80ce9b88a853"
                ),
                Product(
                    name="Wireless Mouse",
                    description="Ergonomic wireless mouse with long battery life",
                    price=29.99,
                    category="Electronics",
                    stock_quantity=100,
                    image_url="https://images.unsplash.com/photo-1527814050087-3793815479db"
                ),
                Product(
                    name="Mechanical Keyboard",
                    description="RGB backlit mechanical keyboard with blue switches",
                    price=89.99,
                    category="Electronics",
                    stock_quantity=50,
                    image_url="https://images.unsplash.com/photo-1587829741301-dc798b83add3"
                ),
                Product(
                    name="Cotton T-Shirt",
                    description="Comfortable 100% cotton t-shirt in various colors",
                    price=19.99,
                    category="Clothing",
                    stock_quantity=200,
                    image_url="https://images.unsplash.com/photo-1521572163474-6864f9cf17ab"
                ),
                Product(
                    name="Denim Jeans",
                    description="Classic fit denim jeans with stretch fabric",
                    price=49.99,
                    category="Clothing",
                    stock_quantity=75,
                    image_url="https://images.unsplash.com/photo-1542272604-787c3835535d"
                ),
                Product(
                    name="Running Shoes",
                    description="Lightweight running shoes with cushioned sole",
                    price=79.99,
                    category="Footwear",
                    stock_quantity=60,
                    image_url="https://images.unsplash.com/photo-1542291026-7eec264c27ff"
                ),
                Product(
                    name="Coffee Maker",
                    description="Programmable coffee maker with thermal carafe",
                    price=59.99,
                    category="Home & Kitchen",
                    stock_quantity=40,
                    image_url="https://images.unsplash.com/photo-1517668808823-f8c76b5e32d2"
                ),
                Product(
                    name="Bluetooth Speaker",
                    description="Portable Bluetooth speaker with 360-degree sound",
                    price=39.99,
                    category="Electronics",
                    stock_quantity=80,
                    image_url="https://images.unsplash.com/photo-1608043152269-423dbba4e7e1"
                ),
                Product(
                    name="Yoga Mat",
                    description="Non-slip yoga mat with carrying strap",
                    price=24.99,
                    category="Sports",
                    stock_quantity=90,
                    image_url="https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f"
                ),
                Product(
                    name="Backpack",
                    description="Water-resistant backpack with laptop compartment",
                    price=44.99,
                    category="Accessories",
                    stock_quantity=55,
                    image_url="https://images.unsplash.com/photo-1553062407-98eeb64c6a62"
                ),
            ]
            db.add_all(sample_products)
            db.commit()
            print("Sample data inserted successfully")
    finally:
        db.close()

def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

