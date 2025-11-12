from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.sql import func
from ..core.database import Base


class Product(Base):
    """
    Product model for e-commerce items.
    """
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    slug = Column(String(255), unique=True, index=True, nullable=False)
    description = Column(Text)

    # Pricing
    price = Column(Float, nullable=False)

    # Category and organization
    category = Column(String(100), index=True, nullable=False)
    brand = Column(String(100))

    # Inventory
    sku = Column(String(100), unique=True, index=True)
    stock = Column(Integer, default=0)

    # Media
    image_url = Column(String)

    # Status and visibility
    is_active = Column(Boolean, default=True, nullable=False, index=True)
    is_featured = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"