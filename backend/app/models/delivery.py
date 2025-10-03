from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Numeric, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
try:
    from app.database import Base
except ImportError:
    from sqlalchemy.ext.declarative import declarative_base
    Base = declarative_base()

class DeliveryStatus(str, enum.Enum):
    ASSIGNED = "assigned"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    FAILED = "failed"
    CANCELLED = "cancelled"

class Delivery(Base):
    __tablename__ = "deliveries"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, unique=True)
    delivery_agent_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    status = Column(Enum(DeliveryStatus), nullable=False, default=DeliveryStatus.ASSIGNED)
    
    # Tracking Information
    pickup_latitude = Column(String(50), nullable=True)
    pickup_longitude = Column(String(50), nullable=True)
    current_latitude = Column(String(50), nullable=True)
    current_longitude = Column(String(50), nullable=True)
    delivery_latitude = Column(String(50), nullable=True)
    delivery_longitude = Column(String(50), nullable=True)
    
    # Timing
    assigned_at = Column(DateTime(timezone=True), server_default=func.now())
    picked_up_at = Column(DateTime(timezone=True), nullable=True)
    estimated_delivery_at = Column(DateTime(timezone=True), nullable=True)
    delivered_at = Column(DateTime(timezone=True), nullable=True)
    
    # Additional Information
    delivery_notes = Column(Text, nullable=True)
    delivery_proof_image = Column(String(255), nullable=True)
    customer_rating = Column(Integer, nullable=True)  # 1-5 rating
    customer_feedback = Column(Text, nullable=True)
    delivery_fee = Column(Numeric(10, 2), nullable=False, default=0)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    order = relationship("Order", back_populates="delivery")
    delivery_agent = relationship("User", back_populates="deliveries")
    
    def __repr__(self):
        return f"<Delivery(id={self.id}, order_id={self.order_id}, status={self.status})>"
