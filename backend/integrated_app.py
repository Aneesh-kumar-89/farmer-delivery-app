#!/usr/bin/env python3
"""
Fully Integrated Farmer Delivery App - Standalone Version
All components in one file for easy testing
"""

from fastapi import FastAPI, Depends, HTTPException, status, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Text, Enum, ForeignKey, Numeric, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, relationship
from sqlalchemy.sql import func
from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from decimal import Decimal
import enum
import json
import uuid
import uvicorn

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./farmer_delivery_integrated.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Configuration
SECRET_KEY = "integrated-secret-key-for-testing"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# Models
class UserRole(str, enum.Enum):
    CUSTOMER = "customer"
    FARMER = "farmer"
    DELIVERY_AGENT = "delivery_agent"
    ADMIN = "admin"

class ProductUnit(str, enum.Enum):
    KG = "kg"
    PIECE = "piece"
    LITER = "liter"

class OrderStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PREPARING = "preparing"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class DeliveryType(str, enum.Enum):
    PICKUP = "pickup"
    DELIVERY = "delivery"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.CUSTOMER)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    products = relationship("Product", back_populates="farmer")
    orders = relationship("Order", back_populates="customer")

class ProductCategory(Base):
    __tablename__ = "product_categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    products = relationship("Product", back_populates="category")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price_per_unit = Column(Numeric(10, 2), nullable=False)
    unit = Column(Enum(ProductUnit), nullable=False, default=ProductUnit.KG)
    quantity_available = Column(Integer, nullable=False, default=0)
    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    category_id = Column(Integer, ForeignKey("product_categories.id"), nullable=False)
    is_organic = Column(Boolean, default=False)
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    farmer = relationship("User", back_populates="products")
    category = relationship("ProductCategory", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String(50), unique=True, nullable=False, index=True)
    customer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(Enum(OrderStatus), nullable=False, default=OrderStatus.PENDING)
    delivery_type = Column(Enum(DeliveryType), nullable=False, default=DeliveryType.DELIVERY)
    subtotal = Column(Numeric(10, 2), nullable=False, default=0)
    delivery_fee = Column(Numeric(10, 2), nullable=False, default=0)
    tax_amount = Column(Numeric(10, 2), nullable=False, default=0)
    total_amount = Column(Numeric(10, 2), nullable=False, default=0)
    delivery_address = Column(Text, nullable=True)
    delivery_city = Column(String(100), nullable=True)
    delivery_state = Column(String(100), nullable=True)
    customer_notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    customer = relationship("User", back_populates="orders")
    order_items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    total_price = Column(Numeric(10, 2), nullable=False)
    
    order = relationship("Order", back_populates="order_items")
    product = relationship("Product", back_populates="order_items")

# Schemas
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
    first_name: str
    last_name: str
    role: UserRole = UserRole.CUSTOMER
    city: Optional[str] = None
    state: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    first_name: str
    last_name: str
    role: UserRole
    is_active: bool
    city: Optional[str] = None
    state: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price_per_unit: Decimal
    unit: ProductUnit
    quantity_available: int
    category_id: int
    is_organic: bool = False

class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price_per_unit: Decimal
    unit: ProductUnit
    quantity_available: int
    farmer_id: int
    category_id: int
    is_organic: bool
    is_available: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int

class OrderCreate(BaseModel):
    delivery_type: DeliveryType
    delivery_address: Optional[str] = None
    delivery_city: Optional[str] = None
    delivery_state: Optional[str] = None
    customer_notes: Optional[str] = None
    items: List[OrderItemCreate]

class OrderResponse(BaseModel):
    id: int
    order_number: str
    customer_id: int
    status: OrderStatus
    delivery_type: DeliveryType
    subtotal: Decimal
    delivery_fee: Decimal
    tax_amount: Decimal
    total_amount: Decimal
    delivery_address: Optional[str] = None
    delivery_city: Optional[str] = None
    delivery_state: Optional[str] = None
    customer_notes: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# Create tables
Base.metadata.create_all(bind=engine)

# Dependencies
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials"
    )
    
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = int(payload.get("sub"))
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise credentials_exception
    return user

def require_role(role: UserRole):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role != role and current_user.role != UserRole.ADMIN:
            raise HTTPException(status_code=403, detail="Not enough permissions")
        return current_user
    return role_checker

# WebSocket Manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[int, WebSocket] = {}
    
    async def connect(self, websocket: WebSocket, user_id: int):
        await websocket.accept()
        self.active_connections[user_id] = websocket
    
    def disconnect(self, user_id: int):
        if user_id in self.active_connections:
            del self.active_connections[user_id]
    
    async def send_personal_message(self, message: dict, user_id: int):
        if user_id in self.active_connections:
            await self.active_connections[user_id].send_text(json.dumps(message))

manager = ConnectionManager()

# FastAPI app
app = FastAPI(
    title="Farmer Delivery App - Fully Integrated",
    description="Complete integrated platform with all features",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize sample data
@app.on_event("startup")
async def startup_event():
    db = SessionLocal()
    try:
        # Create categories
        categories = [
            {"name": "Vegetables", "description": "Fresh vegetables"},
            {"name": "Fruits", "description": "Fresh fruits"},
            {"name": "Herbs", "description": "Fresh herbs"}
        ]
        
        for cat_data in categories:
            existing = db.query(ProductCategory).filter(ProductCategory.name == cat_data["name"]).first()
            if not existing:
                category = ProductCategory(**cat_data)
                db.add(category)
        
        # Create sample users
        users = [
            {
                "email": "admin@test.com", "username": "admin", "password": "admin123",
                "first_name": "Admin", "last_name": "User", "role": UserRole.ADMIN
            },
            {
                "email": "farmer@test.com", "username": "farmer", "password": "farmer123",
                "first_name": "John", "last_name": "Farmer", "role": UserRole.FARMER,
                "city": "Farm City", "state": "CA"
            },
            {
                "email": "customer@test.com", "username": "customer", "password": "customer123",
                "first_name": "Jane", "last_name": "Customer", "role": UserRole.CUSTOMER,
                "city": "Customer City", "state": "CA"
            }
        ]
        
        for user_data in users:
            existing = db.query(User).filter(User.email == user_data["email"]).first()
            if not existing:
                user_data["hashed_password"] = get_password_hash(user_data.pop("password"))
                user = User(**user_data)
                db.add(user)
        
        db.commit()
        print("Sample data initialized")
    except Exception as e:
        print(f"Error initializing data: {e}")
    finally:
        db.close()

# Routes
@app.get("/")
async def root():
    return {
        "message": "Farmer Delivery App - Fully Integrated",
        "status": "running",
        "version": "2.0.0",
        "features": ["Authentication", "Products", "Orders", "WebSocket", "Multi-role"],
        "docs": "/docs"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.now().isoformat(),
            "users": db.query(User).count(),
            "products": db.query(Product).count(),
            "orders": db.query(Order).count()
        }
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(websocket, user_id)
    try:
        while True:
            data = await websocket.receive_text()
            message = {"type": "echo", "data": json.loads(data), "timestamp": datetime.now().isoformat()}
            await manager.send_personal_message(message, user_id)
    except WebSocketDisconnect:
        manager.disconnect(user_id)

# Auth endpoints
@app.post("/api/v1/auth/register", response_model=UserResponse)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter((User.email == user_data.email) | (User.username == user_data.username)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email or username already registered")
    
    hashed_password = get_password_hash(user_data.password)
    db_user = User(
        email=user_data.email,
        username=user_data.username,
        hashed_password=hashed_password,
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        role=user_data.role,
        city=user_data.city,
        state=user_data.state
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/api/v1/auth/login", response_model=Token)
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == login_data.email).first()
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    access_token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/v1/auth/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# Product endpoints
@app.get("/api/v1/categories", response_model=List[CategoryResponse])
async def get_categories(db: Session = Depends(get_db)):
    return db.query(ProductCategory).filter(ProductCategory.is_active == True).all()

@app.get("/api/v1/products", response_model=List[ProductResponse])
async def get_products(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return db.query(Product).filter(Product.is_available == True).offset(skip).limit(limit).all()

@app.post("/api/v1/products", response_model=ProductResponse)
async def create_product(
    product_data: ProductCreate,
    current_user: User = Depends(require_role(UserRole.FARMER)),
    db: Session = Depends(get_db)
):
    db_product = Product(**product_data.dict(), farmer_id=current_user.id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# Order endpoints
@app.post("/api/v1/orders", response_model=OrderResponse)
async def create_order(
    order_data: OrderCreate,
    current_user: User = Depends(require_role(UserRole.CUSTOMER)),
    db: Session = Depends(get_db)
):
    order_number = f"ORD-{uuid.uuid4().hex[:8].upper()}"
    
    db_order = Order(
        order_number=order_number,
        customer_id=current_user.id,
        delivery_type=order_data.delivery_type,
        delivery_address=order_data.delivery_address,
        delivery_city=order_data.delivery_city,
        delivery_state=order_data.delivery_state,
        customer_notes=order_data.customer_notes
    )
    
    db.add(db_order)
    db.flush()
    
    subtotal = Decimal('0.00')
    for item_data in order_data.items:
        product = db.query(Product).filter(Product.id == item_data.product_id).first()
        if not product or product.quantity_available < item_data.quantity:
            raise HTTPException(status_code=400, detail=f"Product {item_data.product_id} not available")
        
        unit_price = product.price_per_unit
        total_price = unit_price * item_data.quantity
        
        order_item = OrderItem(
            order_id=db_order.id,
            product_id=product.id,
            quantity=item_data.quantity,
            unit_price=unit_price,
            total_price=total_price
        )
        
        db.add(order_item)
        subtotal += total_price
        product.quantity_available -= item_data.quantity
    
    delivery_fee = Decimal('5.00') if order_data.delivery_type == DeliveryType.DELIVERY else Decimal('0.00')
    tax_amount = subtotal * Decimal('0.08')
    total_amount = subtotal + delivery_fee + tax_amount
    
    db_order.subtotal = subtotal
    db_order.delivery_fee = delivery_fee
    db_order.tax_amount = tax_amount
    db_order.total_amount = total_amount
    
    db.commit()
    db.refresh(db_order)
    return db_order

@app.get("/api/v1/orders", response_model=List[OrderResponse])
async def get_orders(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role == UserRole.CUSTOMER:
        return db.query(Order).filter(Order.customer_id == current_user.id).all()
    elif current_user.role == UserRole.ADMIN:
        return db.query(Order).all()
    else:
        return []

@app.get("/api/v1/dashboard/stats")
async def get_stats(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    stats = {
        "users": db.query(User).count(),
        "products": db.query(Product).count(),
        "orders": db.query(Order).count(),
        "role": current_user.role.value,
        "timestamp": datetime.now().isoformat()
    }
    
    if current_user.role == UserRole.FARMER:
        stats["my_products"] = db.query(Product).filter(Product.farmer_id == current_user.id).count()
    elif current_user.role == UserRole.CUSTOMER:
        stats["my_orders"] = db.query(Order).filter(Order.customer_id == current_user.id).count()
    
    return stats

if __name__ == "__main__":
    print("=" * 80)
    print("FARMER DELIVERY APP - FULLY INTEGRATED")
    print("=" * 80)
    print("All components integrated in single application")
    print("Multi-role authentication (Admin, Farmer, Customer)")
    print("Complete CRUD operations")
    print("Real-time WebSocket support")
    print("Sample data auto-created")
    print("=" * 80)
    print("Access Points:")
    print("   API Docs: http://localhost:8002/docs")
    print("   Health: http://localhost:8002/health")
    print("   Auth: http://localhost:8002/api/v1/auth")
    print("   Products: http://localhost:8002/api/v1/products")
    print("   Orders: http://localhost:8002/api/v1/orders")
    print("   Stats: http://localhost:8002/api/v1/dashboard/stats")
    print("=" * 80)
    print("Sample Credentials:")
    print("   Admin: admin@test.com / admin123")
    print("   Farmer: farmer@test.com / farmer123")
    print("   Customer: customer@test.com / customer123")
    print("=" * 80)
    
    uvicorn.run("integrated_app:app", host="0.0.0.0", port=8002, reload=True)
