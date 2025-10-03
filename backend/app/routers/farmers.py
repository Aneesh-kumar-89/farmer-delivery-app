from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.database import get_db
from app.models.user import User
from app.models.product import Product, ProductCategory
from app.models.order import Order, OrderStatus
from app.schemas import (
    ProductCreate, ProductUpdate, ProductResponse,
    ProductCategoryResponse, OrderResponse, UserUpdate, UserResponse
)
from app.auth import get_current_farmer

router = APIRouter()

# Product Management
@router.post("/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Create a new product listing."""
    # Verify category exists
    category = db.query(ProductCategory).filter(ProductCategory.id == product_data.category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product category not found"
        )
    
    # Create product
    db_product = Product(
        **product_data.dict(),
        farmer_id=current_user.id
    )
    
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    return db_product

@router.get("/products", response_model=List[ProductResponse])
async def get_farmer_products(
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    category_id: Optional[int] = Query(None),
    is_available: Optional[bool] = Query(None)
):
    """Get all products for the current farmer."""
    query = db.query(Product).filter(Product.farmer_id == current_user.id)
    
    if category_id:
        query = query.filter(Product.category_id == category_id)
    
    if is_available is not None:
        query = query.filter(Product.is_available == is_available)
    
    products = query.offset(skip).limit(limit).all()
    return products

@router.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Get a specific product by ID."""
    product = db.query(Product).filter(
        and_(Product.id == product_id, Product.farmer_id == current_user.id)
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    return product

@router.put("/products/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    product_data: ProductUpdate,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Update a product."""
    product = db.query(Product).filter(
        and_(Product.id == product_id, Product.farmer_id == current_user.id)
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # Verify category exists if being updated
    if product_data.category_id:
        category = db.query(ProductCategory).filter(ProductCategory.id == product_data.category_id).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product category not found"
            )
    
    # Update product
    update_data = product_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    
    db.commit()
    db.refresh(product)
    
    return product

@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Delete a product."""
    product = db.query(Product).filter(
        and_(Product.id == product_id, Product.farmer_id == current_user.id)
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    db.delete(product)
    db.commit()

# Order Management
@router.get("/orders", response_model=List[OrderResponse])
async def get_farmer_orders(
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    status_filter: Optional[OrderStatus] = Query(None, alias="status")
):
    """Get orders containing farmer's products."""
    # Get orders that contain products from this farmer
    query = db.query(Order).join(Order.order_items).join(Order.order_items.property.mapper.class_.product).filter(
        Product.farmer_id == current_user.id
    )
    
    if status_filter:
        query = query.filter(Order.status == status_filter)
    
    orders = query.offset(skip).limit(limit).all()
    return orders

@router.get("/orders/{order_id}", response_model=OrderResponse)
async def get_order(
    order_id: int,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Get a specific order containing farmer's products."""
    order = db.query(Order).join(Order.order_items).join(Order.order_items.property.mapper.class_.product).filter(
        and_(Order.id == order_id, Product.farmer_id == current_user.id)
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    return order

@router.patch("/orders/{order_id}/status")
async def update_order_status(
    order_id: int,
    new_status: OrderStatus,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Update order status (farmer can update to preparing, ready_for_pickup)."""
    allowed_statuses = [OrderStatus.PREPARING, OrderStatus.READY_FOR_PICKUP]
    
    if new_status not in allowed_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Farmers can only update status to: {', '.join([s.value for s in allowed_statuses])}"
        )
    
    order = db.query(Order).join(Order.order_items).join(Order.order_items.property.mapper.class_.product).filter(
        and_(Order.id == order_id, Product.farmer_id == current_user.id)
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    order.status = new_status
    db.commit()
    
    return {"message": f"Order status updated to {new_status.value}"}

# Product Categories
@router.get("/categories", response_model=List[ProductCategoryResponse])
async def get_product_categories(db: Session = Depends(get_db)):
    """Get all active product categories."""
    categories = db.query(ProductCategory).filter(ProductCategory.is_active == True).all()
    return categories

# Profile Management
@router.get("/profile", response_model=UserResponse)
async def get_farmer_profile(current_user: User = Depends(get_current_farmer)):
    """Get farmer profile information."""
    return current_user

@router.put("/profile", response_model=UserResponse)
async def update_farmer_profile(
    profile_data: UserUpdate,
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Update farmer profile information."""
    update_data = profile_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(current_user, field, value)
    
    db.commit()
    db.refresh(current_user)
    
    return current_user

# Dashboard Stats
@router.get("/dashboard/stats")
async def get_farmer_dashboard_stats(
    current_user: User = Depends(get_current_farmer),
    db: Session = Depends(get_db)
):
    """Get dashboard statistics for farmer."""
    # Total products
    total_products = db.query(Product).filter(Product.farmer_id == current_user.id).count()
    
    # Active products
    active_products = db.query(Product).filter(
        and_(Product.farmer_id == current_user.id, Product.is_available == True)
    ).count()
    
    # Total orders containing farmer's products
    total_orders = db.query(Order).join(Order.order_items).join(Order.order_items.property.mapper.class_.product).filter(
        Product.farmer_id == current_user.id
    ).count()
    
    # Pending orders
    pending_orders = db.query(Order).join(Order.order_items).join(Order.order_items.property.mapper.class_.product).filter(
        and_(Product.farmer_id == current_user.id, Order.status.in_([OrderStatus.PENDING, OrderStatus.CONFIRMED]))
    ).count()
    
    return {
        "total_products": total_products,
        "active_products": active_products,
        "total_orders": total_orders,
        "pending_orders": pending_orders
    }
