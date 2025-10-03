from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_

from app.database import get_db
from app.models.user import User, UserRole
from app.models.product import Product, ProductCategory
from app.models.order import Order, OrderItem, OrderStatus
from app.models.delivery import Delivery, DeliveryStatus
from app.schemas import (
    UserResponse, UserUpdate, ProductResponse, ProductCategoryCreate,
    ProductCategoryResponse, OrderResponse, OrderUpdate, DeliveryResponse
)
from app.auth import get_current_admin

router = APIRouter()

# User Management
@router.get("/users", response_model=List[UserResponse])
async def get_all_users(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    role: Optional[UserRole] = Query(None),
    is_active: Optional[bool] = Query(None),
    search: Optional[str] = Query(None)
):
    """Get all users with filtering options."""
    query = db.query(User)
    
    if role:
        query = query.filter(User.role == role)
    
    if is_active is not None:
        query = query.filter(User.is_active == is_active)
    
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                User.first_name.ilike(search_term),
                User.last_name.ilike(search_term),
                User.email.ilike(search_term),
                User.username.ilike(search_term)
            )
        )
    
    users = query.offset(skip).limit(limit).all()
    return users

@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Get a specific user by ID."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@router.patch("/users/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Update user information."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    update_data = user_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user

@router.patch("/users/{user_id}/activate")
async def activate_user(
    user_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Activate a user account."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.is_active = True
    db.commit()
    return {"message": f"User {user.email} activated successfully"}

@router.patch("/users/{user_id}/deactivate")
async def deactivate_user(
    user_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Deactivate a user account."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if user.role == UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot deactivate admin users"
        )
    
    user.is_active = False
    db.commit()
    return {"message": f"User {user.email} deactivated successfully"}

# Product Management
@router.get("/products", response_model=List[ProductResponse])
async def get_all_products(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    farmer_id: Optional[int] = Query(None),
    category_id: Optional[int] = Query(None),
    is_available: Optional[bool] = Query(None)
):
    """Get all products with filtering options."""
    query = db.query(Product)
    
    if farmer_id:
        query = query.filter(Product.farmer_id == farmer_id)
    
    if category_id:
        query = query.filter(Product.category_id == category_id)
    
    if is_available is not None:
        query = query.filter(Product.is_available == is_available)
    
    products = query.offset(skip).limit(limit).all()
    return products

@router.patch("/products/{product_id}/feature")
async def toggle_product_featured(
    product_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Toggle product featured status."""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    product.is_featured = not product.is_featured
    db.commit()
    
    status_text = "featured" if product.is_featured else "unfeatured"
    return {"message": f"Product {product.name} {status_text} successfully"}

# Product Category Management
@router.post("/categories", response_model=ProductCategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_product_category(
    category_data: ProductCategoryCreate,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Create a new product category."""
    # Check if category already exists
    existing_category = db.query(ProductCategory).filter(
        ProductCategory.name == category_data.name
    ).first()
    
    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category with this name already exists"
        )
    
    db_category = ProductCategory(**category_data.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    
    return db_category

@router.get("/categories", response_model=List[ProductCategoryResponse])
async def get_all_categories(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Get all product categories."""
    categories = db.query(ProductCategory).all()
    return categories

@router.patch("/categories/{category_id}")
async def update_category(
    category_id: int,
    category_data: ProductCategoryCreate,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Update a product category."""
    category = db.query(ProductCategory).filter(ProductCategory.id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    update_data = category_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(category, field, value)
    
    db.commit()
    db.refresh(category)
    return category

@router.delete("/categories/{category_id}")
async def delete_category(
    category_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Delete a product category."""
    category = db.query(ProductCategory).filter(ProductCategory.id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    # Check if category has products
    products_count = db.query(Product).filter(Product.category_id == category_id).count()
    if products_count > 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete category with existing products"
        )
    
    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully"}

# Order Management
@router.get("/orders", response_model=List[OrderResponse])
async def get_all_orders(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    status_filter: Optional[OrderStatus] = Query(None, alias="status"),
    customer_id: Optional[int] = Query(None)
):
    """Get all orders with filtering options."""
    query = db.query(Order)
    
    if status_filter:
        query = query.filter(Order.status == status_filter)
    
    if customer_id:
        query = query.filter(Order.customer_id == customer_id)
    
    orders = query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()
    return orders

@router.patch("/orders/{order_id}", response_model=OrderResponse)
async def update_order_admin(
    order_id: int,
    order_data: OrderUpdate,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Update order (admin has full access)."""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    update_data = order_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    return order

# Delivery Management
@router.get("/deliveries", response_model=List[DeliveryResponse])
async def get_all_deliveries(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    status_filter: Optional[DeliveryStatus] = Query(None, alias="status"),
    delivery_agent_id: Optional[int] = Query(None)
):
    """Get all deliveries with filtering options."""
    query = db.query(Delivery)
    
    if status_filter:
        query = query.filter(Delivery.status == status_filter)
    
    if delivery_agent_id:
        query = query.filter(Delivery.delivery_agent_id == delivery_agent_id)
    
    deliveries = query.order_by(Delivery.created_at.desc()).offset(skip).limit(limit).all()
    return deliveries

@router.patch("/deliveries/{delivery_id}/assign")
async def assign_delivery_agent(
    delivery_id: int,
    delivery_agent_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Assign a delivery to a delivery agent."""
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    if not delivery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery not found"
        )
    
    # Verify delivery agent exists and has correct role
    agent = db.query(User).filter(
        and_(User.id == delivery_agent_id, User.role == UserRole.DELIVERY_AGENT)
    ).first()
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery agent not found"
        )
    
    delivery.delivery_agent_id = delivery_agent_id
    db.commit()
    
    return {"message": f"Delivery assigned to {agent.first_name} {agent.last_name}"}

# Dashboard and Analytics
@router.get("/dashboard/stats")
async def get_admin_dashboard_stats(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """Get comprehensive dashboard statistics."""
    # User statistics
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active == True).count()
    farmers_count = db.query(User).filter(User.role == UserRole.FARMER).count()
    customers_count = db.query(User).filter(User.role == UserRole.CUSTOMER).count()
    delivery_agents_count = db.query(User).filter(User.role == UserRole.DELIVERY_AGENT).count()
    
    # Product statistics
    total_products = db.query(Product).count()
    active_products = db.query(Product).filter(Product.is_available == True).count()
    featured_products = db.query(Product).filter(Product.is_featured == True).count()
    
    # Order statistics
    total_orders = db.query(Order).count()
    pending_orders = db.query(Order).filter(Order.status == OrderStatus.PENDING).count()
    completed_orders = db.query(Order).filter(Order.status == OrderStatus.DELIVERED).count()
    cancelled_orders = db.query(Order).filter(Order.status == OrderStatus.CANCELLED).count()
    
    # Revenue statistics
    total_revenue = db.query(func.sum(Order.total_amount)).filter(
        Order.status == OrderStatus.DELIVERED
    ).scalar() or 0
    
    # Delivery statistics
    total_deliveries = db.query(Delivery).count()
    active_deliveries = db.query(Delivery).filter(
        Delivery.status.in_([DeliveryStatus.ASSIGNED, DeliveryStatus.PICKED_UP, DeliveryStatus.IN_TRANSIT])
    ).count()
    completed_deliveries = db.query(Delivery).filter(
        Delivery.status == DeliveryStatus.DELIVERED
    ).count()
    
    return {
        "users": {
            "total": total_users,
            "active": active_users,
            "farmers": farmers_count,
            "customers": customers_count,
            "delivery_agents": delivery_agents_count
        },
        "products": {
            "total": total_products,
            "active": active_products,
            "featured": featured_products
        },
        "orders": {
            "total": total_orders,
            "pending": pending_orders,
            "completed": completed_orders,
            "cancelled": cancelled_orders
        },
        "revenue": {
            "total": float(total_revenue)
        },
        "deliveries": {
            "total": total_deliveries,
            "active": active_deliveries,
            "completed": completed_deliveries
        }
    }

@router.get("/dashboard/recent-activity")
async def get_recent_activity(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
    limit: int = Query(10, ge=1, le=50)
):
    """Get recent platform activity."""
    # Recent orders
    recent_orders = db.query(Order).order_by(Order.created_at.desc()).limit(limit).all()
    
    # Recent user registrations
    recent_users = db.query(User).order_by(User.created_at.desc()).limit(limit).all()
    
    # Recent products
    recent_products = db.query(Product).order_by(Product.created_at.desc()).limit(limit).all()
    
    return {
        "recent_orders": [
            {
                "id": order.id,
                "order_number": order.order_number,
                "customer_name": f"{order.customer.first_name} {order.customer.last_name}",
                "total_amount": float(order.total_amount),
                "status": order.status.value,
                "created_at": order.created_at
            }
            for order in recent_orders
        ],
        "recent_users": [
            {
                "id": user.id,
                "name": f"{user.first_name} {user.last_name}",
                "email": user.email,
                "role": user.role.value,
                "created_at": user.created_at
            }
            for user in recent_users
        ],
        "recent_products": [
            {
                "id": product.id,
                "name": product.name,
                "farmer_name": f"{product.farmer.first_name} {product.farmer.last_name}",
                "price": float(product.price_per_unit),
                "created_at": product.created_at
            }
            for product in recent_products
        ]
    }
