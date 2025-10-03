from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List
from datetime import datetime
from decimal import Decimal
from app.models.user import UserRole
from app.models.product import ProductUnit
from app.models.order import OrderStatus, PaymentStatus, DeliveryType
from app.models.delivery import DeliveryStatus

# Base Schemas
class BaseSchema(BaseModel):
    class Config:
        from_attributes = True

# User Schemas
class UserBase(BaseSchema):
    email: EmailStr
    username: str
    first_name: str
    last_name: str
    phone_number: Optional[str] = None
    role: UserRole
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None

class UserCreate(UserBase):
    password: str
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v

class UserUpdate(BaseSchema):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    profile_image: Optional[str] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    profile_image: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

# Authentication Schemas
class Token(BaseSchema):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenData(BaseSchema):
    user_id: Optional[int] = None
    email: Optional[str] = None

class LoginRequest(BaseSchema):
    email: EmailStr
    password: str

# Product Category Schemas
class ProductCategoryBase(BaseSchema):
    name: str
    description: Optional[str] = None
    image_url: Optional[str] = None

class ProductCategoryCreate(ProductCategoryBase):
    pass

class ProductCategoryResponse(ProductCategoryBase):
    id: int
    is_active: bool
    created_at: datetime

# Product Schemas
class ProductBase(BaseSchema):
    name: str
    description: Optional[str] = None
    price_per_unit: Decimal
    unit: ProductUnit
    quantity_available: int
    minimum_order_quantity: int = 1
    category_id: int
    image_urls: Optional[str] = None
    is_organic: bool = False
    harvest_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseSchema):
    name: Optional[str] = None
    description: Optional[str] = None
    price_per_unit: Optional[Decimal] = None
    unit: Optional[ProductUnit] = None
    quantity_available: Optional[int] = None
    minimum_order_quantity: Optional[int] = None
    category_id: Optional[int] = None
    image_urls: Optional[str] = None
    is_organic: Optional[bool] = None
    harvest_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None
    is_available: Optional[bool] = None

class ProductResponse(ProductBase):
    id: int
    farmer_id: int
    is_available: bool
    is_featured: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    farmer: Optional[UserResponse] = None
    category: Optional[ProductCategoryResponse] = None

# Order Item Schemas
class OrderItemBase(BaseSchema):
    product_id: int
    quantity: int
    special_instructions: Optional[str] = None

class OrderItemCreate(OrderItemBase):
    pass

class OrderItemResponse(OrderItemBase):
    id: int
    unit_price: Decimal
    total_price: Decimal
    product: Optional[ProductResponse] = None

# Order Schemas
class OrderBase(BaseSchema):
    delivery_type: DeliveryType
    delivery_address: Optional[str] = None
    delivery_city: Optional[str] = None
    delivery_state: Optional[str] = None
    delivery_postal_code: Optional[str] = None
    delivery_instructions: Optional[str] = None
    requested_delivery_time: Optional[datetime] = None
    customer_notes: Optional[str] = None

class OrderCreate(OrderBase):
    items: List[OrderItemCreate]

class OrderUpdate(BaseSchema):
    status: Optional[OrderStatus] = None
    payment_status: Optional[PaymentStatus] = None
    delivery_address: Optional[str] = None
    delivery_city: Optional[str] = None
    delivery_state: Optional[str] = None
    delivery_postal_code: Optional[str] = None
    delivery_instructions: Optional[str] = None
    requested_delivery_time: Optional[datetime] = None
    estimated_delivery_time: Optional[datetime] = None
    customer_notes: Optional[str] = None
    admin_notes: Optional[str] = None

class OrderResponse(OrderBase):
    id: int
    order_number: str
    customer_id: int
    status: OrderStatus
    payment_status: PaymentStatus
    subtotal: Decimal
    delivery_fee: Decimal
    tax_amount: Decimal
    total_amount: Decimal
    estimated_delivery_time: Optional[datetime] = None
    actual_delivery_time: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    customer: Optional[UserResponse] = None
    order_items: List[OrderItemResponse] = []

# Delivery Schemas
class DeliveryBase(BaseSchema):
    delivery_notes: Optional[str] = None

class DeliveryCreate(DeliveryBase):
    order_id: int
    delivery_agent_id: Optional[int] = None

class DeliveryUpdate(BaseSchema):
    status: Optional[DeliveryStatus] = None
    current_latitude: Optional[str] = None
    current_longitude: Optional[str] = None
    delivery_notes: Optional[str] = None
    delivery_proof_image: Optional[str] = None
    customer_rating: Optional[int] = None
    customer_feedback: Optional[str] = None

class DeliveryResponse(DeliveryBase):
    id: int
    order_id: int
    delivery_agent_id: Optional[int] = None
    status: DeliveryStatus
    current_latitude: Optional[str] = None
    current_longitude: Optional[str] = None
    assigned_at: datetime
    picked_up_at: Optional[datetime] = None
    estimated_delivery_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None
    delivery_proof_image: Optional[str] = None
    customer_rating: Optional[int] = None
    customer_feedback: Optional[str] = None
    delivery_fee: Decimal
    created_at: datetime
    updated_at: Optional[datetime] = None
    order: Optional[OrderResponse] = None
    delivery_agent: Optional[UserResponse] = None

# Pagination Schema
class PaginatedResponse(BaseSchema):
    items: List
    total: int
    page: int
    size: int
    pages: int
