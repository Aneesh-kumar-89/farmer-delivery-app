from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from sqlalchemy import and_, func
from datetime import datetime
import json

from app.database import get_db
from app.models.user import User
from app.models.order import Order, OrderStatus
from app.models.delivery import Delivery, DeliveryStatus
from app.schemas import DeliveryResponse, DeliveryUpdate, OrderResponse, UserResponse
from app.auth import get_current_delivery_agent, get_current_user

router = APIRouter()

# WebSocket connection manager for real-time tracking
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.user_connections: dict = {}
    
    async def connect(self, websocket: WebSocket, user_id: int):
        await websocket.accept()
        self.active_connections.append(websocket)
        self.user_connections[user_id] = websocket
    
    def disconnect(self, websocket: WebSocket, user_id: int):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        if user_id in self.user_connections:
            del self.user_connections[user_id]
    
    async def send_personal_message(self, message: str, user_id: int):
        if user_id in self.user_connections:
            await self.user_connections[user_id].send_text(message)
    
    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

# WebSocket endpoint for real-time delivery tracking
@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int, db: Session = Depends(get_db)):
    await manager.connect(websocket, user_id)
    try:
        while True:
            data = await websocket.receive_text()
            # Handle incoming messages if needed
            await websocket.send_text(f"Message received: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)

# Delivery Management
@router.get("/available-orders", response_model=List[OrderResponse])
async def get_available_orders(
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100)
):
    """Get orders available for delivery assignment."""
    # Orders that are ready for pickup and don't have a delivery assigned
    orders = db.query(Order).outerjoin(Delivery).filter(
        and_(
            Order.status == OrderStatus.READY_FOR_PICKUP,
            Delivery.id.is_(None)  # No delivery record exists
        )
    ).offset(skip).limit(limit).all()
    
    return orders

@router.post("/accept-order/{order_id}", response_model=DeliveryResponse)
async def accept_delivery_order(
    order_id: int,
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db)
):
    """Accept a delivery order."""
    # Check if order exists and is available for delivery
    order = db.query(Order).filter(
        and_(
            Order.id == order_id,
            Order.status == OrderStatus.READY_FOR_PICKUP
        )
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found or not ready for pickup"
        )
    
    # Check if delivery already exists
    existing_delivery = db.query(Delivery).filter(Delivery.order_id == order_id).first()
    if existing_delivery:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Order already assigned to a delivery agent"
        )
    
    # Create delivery record
    delivery = Delivery(
        order_id=order_id,
        delivery_agent_id=current_user.id,
        status=DeliveryStatus.ASSIGNED,
        delivery_latitude=order.delivery_latitude,
        delivery_longitude=order.delivery_longitude,
        delivery_fee=order.delivery_fee
    )
    
    db.add(delivery)
    
    # Update order status
    order.status = OrderStatus.OUT_FOR_DELIVERY
    
    db.commit()
    db.refresh(delivery)
    
    # Send real-time notification to customer
    await manager.send_personal_message(
        json.dumps({
            "type": "delivery_assigned",
            "order_id": order_id,
            "delivery_agent": f"{current_user.first_name} {current_user.last_name}",
            "message": "Your order has been assigned to a delivery agent"
        }),
        order.customer_id
    )
    
    return delivery

@router.get("/my-deliveries", response_model=List[DeliveryResponse])
async def get_my_deliveries(
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status_filter: Optional[DeliveryStatus] = Query(None, alias="status")
):
    """Get delivery agent's assigned deliveries."""
    query = db.query(Delivery).filter(Delivery.delivery_agent_id == current_user.id)
    
    if status_filter:
        query = query.filter(Delivery.status == status_filter)
    
    deliveries = query.order_by(Delivery.created_at.desc()).offset(skip).limit(limit).all()
    return deliveries

@router.get("/deliveries/{delivery_id}", response_model=DeliveryResponse)
async def get_delivery_details(
    delivery_id: int,
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db)
):
    """Get detailed information about a specific delivery."""
    delivery = db.query(Delivery).filter(
        and_(
            Delivery.id == delivery_id,
            Delivery.delivery_agent_id == current_user.id
        )
    ).first()
    
    if not delivery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery not found"
        )
    
    return delivery

@router.patch("/deliveries/{delivery_id}", response_model=DeliveryResponse)
async def update_delivery_status(
    delivery_id: int,
    delivery_data: DeliveryUpdate,
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db)
):
    """Update delivery status and location."""
    delivery = db.query(Delivery).filter(
        and_(
            Delivery.id == delivery_id,
            Delivery.delivery_agent_id == current_user.id
        )
    ).first()
    
    if not delivery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery not found"
        )
    
    # Update delivery fields
    update_data = delivery_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(delivery, field, value)
    
    # Update timestamps based on status
    if delivery_data.status:
        if delivery_data.status == DeliveryStatus.PICKED_UP:
            delivery.picked_up_at = datetime.utcnow()
            delivery.order.status = OrderStatus.OUT_FOR_DELIVERY
        elif delivery_data.status == DeliveryStatus.DELIVERED:
            delivery.delivered_at = datetime.utcnow()
            delivery.order.status = OrderStatus.DELIVERED
            delivery.order.actual_delivery_time = datetime.utcnow()
    
    db.commit()
    db.refresh(delivery)
    
    # Send real-time update to customer
    status_messages = {
        DeliveryStatus.PICKED_UP: "Your order has been picked up and is on the way",
        DeliveryStatus.IN_TRANSIT: "Your order is in transit",
        DeliveryStatus.DELIVERED: "Your order has been delivered"
    }
    
    if delivery_data.status in status_messages:
        await manager.send_personal_message(
            json.dumps({
                "type": "delivery_status_update",
                "order_id": delivery.order_id,
                "status": delivery_data.status.value,
                "message": status_messages[delivery_data.status],
                "current_location": {
                    "latitude": delivery_data.current_latitude,
                    "longitude": delivery_data.current_longitude
                } if delivery_data.current_latitude and delivery_data.current_longitude else None
            }),
            delivery.order.customer_id
        )
    
    return delivery

@router.post("/deliveries/{delivery_id}/complete")
async def complete_delivery(
    delivery_id: int,
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db)
):
    """Mark delivery as completed."""
    delivery = db.query(Delivery).filter(
        and_(
            Delivery.id == delivery_id,
            Delivery.delivery_agent_id == current_user.id
        )
    ).first()
    
    if not delivery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery not found"
        )
    
    if delivery.status == DeliveryStatus.DELIVERED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Delivery already completed"
        )
    
    # Update delivery and order status
    delivery.status = DeliveryStatus.DELIVERED
    delivery.delivered_at = datetime.utcnow()
    delivery.order.status = OrderStatus.DELIVERED
    delivery.order.actual_delivery_time = datetime.utcnow()
    
    db.commit()
    
    # Send completion notification to customer
    await manager.send_personal_message(
        json.dumps({
            "type": "delivery_completed",
            "order_id": delivery.order_id,
            "message": "Your order has been successfully delivered!"
        }),
        delivery.order.customer_id
    )
    
    return {"message": "Delivery completed successfully"}

# Location Updates
@router.post("/deliveries/{delivery_id}/location")
async def update_delivery_location(
    delivery_id: int,
    latitude: str,
    longitude: str,
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db)
):
    """Update delivery agent's current location."""
    delivery = db.query(Delivery).filter(
        and_(
            Delivery.id == delivery_id,
            Delivery.delivery_agent_id == current_user.id
        )
    ).first()
    
    if not delivery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Delivery not found"
        )
    
    # Update location
    delivery.current_latitude = latitude
    delivery.current_longitude = longitude
    
    db.commit()
    
    # Send location update to customer
    await manager.send_personal_message(
        json.dumps({
            "type": "location_update",
            "order_id": delivery.order_id,
            "location": {
                "latitude": latitude,
                "longitude": longitude
            }
        }),
        delivery.order.customer_id
    )
    
    return {"message": "Location updated successfully"}

# Profile Management
@router.get("/profile", response_model=UserResponse)
async def get_delivery_agent_profile(current_user: User = Depends(get_current_delivery_agent)):
    """Get delivery agent profile information."""
    return current_user

# Dashboard Stats
@router.get("/dashboard/stats")
async def get_delivery_agent_stats(
    current_user: User = Depends(get_current_delivery_agent),
    db: Session = Depends(get_db)
):
    """Get dashboard statistics for delivery agent."""
    # Total deliveries
    total_deliveries = db.query(Delivery).filter(
        Delivery.delivery_agent_id == current_user.id
    ).count()
    
    # Completed deliveries
    completed_deliveries = db.query(Delivery).filter(
        and_(
            Delivery.delivery_agent_id == current_user.id,
            Delivery.status == DeliveryStatus.DELIVERED
        )
    ).count()
    
    # Active deliveries
    active_deliveries = db.query(Delivery).filter(
        and_(
            Delivery.delivery_agent_id == current_user.id,
            Delivery.status.in_([DeliveryStatus.ASSIGNED, DeliveryStatus.PICKED_UP, DeliveryStatus.IN_TRANSIT])
        )
    ).count()
    
    # Average rating
    avg_rating = db.query(func.avg(Delivery.customer_rating)).filter(
        and_(
            Delivery.delivery_agent_id == current_user.id,
            Delivery.customer_rating.isnot(None)
        )
    ).scalar() or 0
    
    return {
        "total_deliveries": total_deliveries,
        "completed_deliveries": completed_deliveries,
        "active_deliveries": active_deliveries,
        "average_rating": round(float(avg_rating), 2)
    }
