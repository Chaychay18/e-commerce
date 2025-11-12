from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.schemas.order import OrderCreate, OrderResponse, OrderItemCreate, OrderItemResponse

# Add these aliases for convenience
Product = ProductResponse
User = UserResponse
Order = OrderResponse
OrderItem = OrderItemResponse

__all__ = [
    'UserCreate', 'UserResponse', 'UserLogin', 'Token',
    'ProductCreate', 'ProductResponse', 'ProductUpdate',
    'OrderCreate', 'OrderResponse', 'OrderItemCreate', 'OrderItemResponse',
    'Product', 'User', 'Order', 'OrderItem'  # Add aliases
]