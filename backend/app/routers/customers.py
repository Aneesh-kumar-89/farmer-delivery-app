from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from decimal import Decimal
import uuid

from app.database import get_db
from app.models.user import User
from app.models.product import Product, ProductCategory
from app.models.order import Order, OrderItem, OrderStatus, PaymentStatus
from app.schemas import (
    ProductResponse, ProductCategoryResponse, OrderCreate, OrderResponse,
    OrderUpdate, UserUpdate, UserResponse
)
from app.auth import get_current_customer

router = APIRouter()

# Product Browsing
@router.get("/products", response_model=List[ProductResponse])
async def browse_products(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    category_id: Optional[int] = Query(None),
    search: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    is_organic: Optional[bool] = Query(None),
    city: Optional[str] = Query(None)
):
    """Browse available products with filtering options."""
    query = db.query(Product).filter(
        and_(Product.is_available == True, Product.quantity_available > 0)
    )
    
    # Category filter
    if category_id:
        query = query.filter(Product.category_id == category_id)
    
    # Search filter
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                Product.name.ilike(search_term),
                Product.description.ilike(search_term)
            )
        )
    
    # Price range filter
    if min_price is not None:
        query = query.filter(Product.price_per_unit >= min_price)
    if max_price is not None:
        query = query.filter(Product.price_per_unit <= max_price)
    
    # Organic filter
    if is_organic is not None:
        query = query.filter(Product.is_organic == is_organic)
    
    # Location filter (farmer's city)
    if city:
        query = query.join(Product.farmer).filter(User.city.ilike(f"%{city}%"))
    
    # Order by featured first, then by created date
    query = query.order_by(Product.is_featured.desc(), Product.created_at.desc())
    
    products = query.offset(skip).limit(limit).all()
    return products

@router.get("/products/{product_id}", response_model=ProductResponse)
async def get_product_details(
    product_id: int,
    db: Session = Depends(get_db)
):
    """Get detailed information about a specific product."""
    product = db.query(Product).filter(
        and_(Product.id == product_id, Product.is_available == True)
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found or not available"
        )
    
    return product

@router.get("/categories", response_model=List[ProductCategoryResponse])
async def get_product_categories(db: Session = Depends(get_db)):
    """Get all active product categories."""
    categories = db.query(ProductCategory).filter(ProductCategory.is_active == True).all()
    return categories

@router.get("/featured-products", response_model=List[ProductResponse])
async def get_featured_products(
    db: Session = Depends(get_db),
    limit: int = Query(10, ge=1, le=50)
):
    """Get featured products."""
    products = db.query(Product).filter(
        and_(
            Product.is_available == True,
            Product.is_featured == True,
            Product.quantity_available > 0
        )
    ).limit(limit).all()
    
    return products

# Order Management
@router.post("/orders", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(
    order_data: OrderCreate,
    current_user: User = Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    """Create a new order."""
    if not order_data.items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Order must contain at least one item"
        )
    
    # Generate unique order number
    order_number = f"ORD-{uuid.uuid4().hex[:8].upper()}"
    
    # Create order
    db_order = Order(
        order_number=order_number,
        customer_id=current_user.id,
        delivery_type=order_data.delivery_type,
        delivery_address=order_data.delivery_address,
        delivery_city=order_data.delivery_city,
        delivery_state=order_data.delivery_state,
        delivery_postal_code=order_data.delivery_postal_code,
        delivery_instructions=order_data.delivery_instructions,
        requested_delivery_time=order_data.requested_delivery_time,
        customer_notes=order_data.customer_notes
    )
    
    db.add(db_order)
    db.flush()  # Get the order ID
    
    # Process order items
    subtotal = Decimal('0.00')
    
    for item_data in order_data.items:
        # Verify product exists and is available
        product = db.query(Product).filter(
            and_(
                Product.id == item_data.product_id,
                Product.is_available == True,
                Product.quantity_available >= item_data.quantity
            )
        ).first()
        
        if not product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product {item_data.product_id} is not available or insufficient quantity"
            )
        
        # Check minimum order quantity
        if item_data.quantity < product.minimum_order_quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Minimum order quantity for {product.name} is {product.minimum_order_quantity}"
            )
        
        # Create order item
        unit_price = product.price_per_unit
        total_price = unit_price * item_data.quantity
        
        order_item = OrderItem(
            order_id=db_order.id,
            product_id=product.id,
            quantity=item_data.quantity,
            unit_price=unit_price,
            total_price=total_price,
            special_instructions=item_data.special_instructions
        )
        
        db.add(order_item)
        subtotal += total_price
        
        # Update product quantity
        product.quantity_available -= item_data.quantity
    
    # Calculate totals
    delivery_fee = Decimal('5.00') if order_data.delivery_type.value == 'delivery' else Decimal('0.00')
    tax_rate = Decimal('0.08')  # 8% tax
    tax_amount = subtotal * tax_rate
    total_amount = subtotal + delivery_fee + tax_amount
    
    # Update order totals
    db_order.subtotal = subtotal
    db_order.delivery_fee = delivery_fee
    db_order.tax_amount = tax_amount
    db_order.total_amount = total_amount
    
    db.commit()
    db.refresh(db_order)
    
    return db_order

@router.get("/orders", response_model=List[OrderResponse])
async def get_customer_orders(
    current_user: User = Depends(get_current_customer),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status_filter: Optional[OrderStatus] = Query(None, alias="status")
):
    """Get customer's orders."""
    query = db.query(Order).filter(Order.customer_id == current_user.id)
    
    if status_filter:
        query = query.filter(Order.status == status_filter)
    
    orders = query.order_by(Order.created_at.desc()).offset(skip).limit(limit).all()
    return orders

@router.get("/orders/{order_id}", response_model=OrderResponse)
async def get_order_details(
    order_id: int,
    current_user: User = Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    """Get detailed information about a specific order."""
    order = db.query(Order).filter(
        and_(Order.id == order_id, Order.customer_id == current_user.id)
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    return order

@router.patch("/orders/{order_id}", response_model=OrderResponse)
async def update_order(
    order_id: int,
    order_data: OrderUpdate,
    current_user: User = Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    """Update order details (limited fields for customers)."""
    order = db.query(Order).filter(
        and_(Order.id == order_id, Order.customer_id == current_user.id)
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # Customers can only update certain fields and only for pending orders
    if order.status not in [OrderStatus.PENDING]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Order cannot be modified after confirmation"
        )
    
    # Allow only specific fields to be updated by customers
    allowed_fields = {
        'delivery_address', 'delivery_city', 'delivery_state', 
        'delivery_postal_code', 'delivery_instructions', 
        'requested_delivery_time', 'customer_notes'
    }
    
    update_data = order_data.dict(exclude_unset=True)
    filtered_data = {k: v for k, v in update_data.items() if k in allowed_fields}
    
    for field, value in filtered_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    
    return order

@router.delete("/orders/{order_id}")
async def cancel_order(
    order_id: int,
    current_user: User = Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    """Cancel an order (only if pending or confirmed)."""
    order = db.query(Order).filter(
        and_(Order.id == order_id, Order.customer_id == current_user.id)
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
    
    # Can only cancel pending or confirmed orders
    if order.status not in [OrderStatus.PENDING, OrderStatus.CONFIRMED]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Order cannot be cancelled at this stage"
        )
    
    # Restore product quantities
    for item in order.order_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if product:
            product.quantity_available += item.quantity
    
    # Update order status
    order.status = OrderStatus.CANCELLED
    db.commit()
    
    return {"message": "Order cancelled successfully"}

# Profile Management
@router.get("/profile", response_model=UserResponse)
async def get_customer_profile(current_user: User = Depends(get_current_customer)):
    """Get customer profile information."""
    return current_user

@router.put("/profile", response_model=UserResponse)
async def update_customer_profile(
    profile_data: UserUpdate,
    current_user: User = Depends(get_current_customer),
    db: Session = Depends(get_db)
):
    """Update customer profile information."""
    update_data = profile_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(current_user, field, value)
    
    db.commit()
    db.refresh(current_user)
    
    return current_user

# Search and Recommendations
@router.get("/search", response_model=List[ProductResponse])
async def search_products(
    q: str = Query(..., min_length=2),
    db: Session = Depends(get_db),
    limit: int = Query(20, ge=1, le=100)
):
    """Search products by name, description, or farmer name."""
    search_term = f"%{q}%"
    
    products = db.query(Product).join(Product.farmer).filter(
        and_(
            Product.is_available == True,
            Product.quantity_available > 0,
            or_(
                Product.name.ilike(search_term),
                Product.description.ilike(search_term),
                func.concat(User.first_name, ' ', User.last_name).ilike(search_term)
            )
        )
    ).limit(limit).all()
    
    return products
