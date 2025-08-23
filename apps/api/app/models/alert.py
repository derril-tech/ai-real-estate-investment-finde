"""
YieldScout AI - Alert Database Model
Saved searches and property alerts
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class AlertType(str, enum.Enum):
    """Alert types."""
    PROPERTY_SEARCH = "property_search"
    PRICE_CHANGE = "price_change"
    NEW_LISTING = "new_listing"
    STATUS_CHANGE = "status_change"
    MARKET_UPDATE = "market_update"
    CUSTOM = "custom"

class AlertFrequency(str, enum.Enum):
    """Alert frequencies."""
    IMMEDIATE = "immediate"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

class AlertStatus(str, enum.Enum):
    """Alert status."""
    ACTIVE = "active"
    PAUSED = "paused"
    INACTIVE = "inactive"

class Alert(Base):
    """
    Alert model for saved searches and property notifications.
    
    Stores user alerts for property searches, price changes,
    new listings, and market updates.
    """
    
    # User relationship
    user_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the user who created this alert"
    )
    
    # Alert metadata
    name = Column(
        String(255),
        nullable=False,
        comment="Alert name"
    )
    
    description = Column(
        Text,
        nullable=True,
        comment="Alert description"
    )
    
    alert_type = Column(
        Enum(AlertType),
        nullable=False,
        comment="Type of alert"
    )
    
    status = Column(
        Enum(AlertStatus),
        default=AlertStatus.ACTIVE,
        nullable=False,
        comment="Alert status"
    )
    
    frequency = Column(
        Enum(AlertFrequency),
        default=AlertFrequency.DAILY,
        nullable=False,
        comment="Alert frequency"
    )
    
    # Search criteria
    query_json = Column(
        JSONB,
        nullable=False,
        comment="Search query and filters"
    )
    
    # Geographic filters
    location_filters = Column(
        JSONB,
        nullable=True,
        comment="Location-based filters"
    )
    
    # Property filters
    property_filters = Column(
        JSONB,
        nullable=True,
        comment="Property-specific filters"
    )
    
    # Financial filters
    financial_filters = Column(
        JSONB,
        nullable=True,
        comment="Financial criteria filters"
    )
    
    # Market filters
    market_filters = Column(
        JSONB,
        nullable=True,
        comment="Market-based filters"
    )
    
    # Notification settings
    email_notifications = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether to send email notifications"
    )
    
    push_notifications = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether to send push notifications"
    )
    
    sms_notifications = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether to send SMS notifications"
    )
    
    # Alert history
    last_triggered_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When alert was last triggered"
    )
    
    trigger_count = Column(
        Integer,
        default=0,
        nullable=False,
        comment="Number of times alert has been triggered"
    )
    
    last_sent_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When notification was last sent"
    )
    
    # Results tracking
    last_results_count = Column(
        Integer,
        nullable=True,
        comment="Number of results in last search"
    )
    
    total_results_seen = Column(
        Integer,
        default=0,
        nullable=False,
        comment="Total number of results seen"
    )
    
    # Custom settings
    max_results_per_alert = Column(
        Integer,
        default=10,
        nullable=False,
        comment="Maximum results per alert"
    )
    
    include_photos = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether to include photos in alerts"
    )
    
    include_analysis = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether to include AI analysis in alerts"
    )
    
    # Metadata
    is_public = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether alert is publicly shareable"
    )
    
    tags = Column(
        JSONB,
        nullable=True,
        comment="Tags for organizing alerts"
    )
    
    # Relationships
    user = relationship("User", back_populates="alerts")
    
    def __init__(self, **kwargs):
        """Initialize alert with default values."""
        super().__init__(**kwargs)
        if not self.query_json:
            self.query_json = {}
    
    @property
    def is_active(self) -> bool:
        """Check if alert is active."""
        return self.status == AlertStatus.ACTIVE
    
    @property
    def days_since_last_trigger(self) -> Optional[int]:
        """Calculate days since last trigger."""
        if self.last_triggered_at:
            return (datetime.utcnow() - self.last_triggered_at).days
        return None
    
    @property
    def days_since_last_sent(self) -> Optional[int]:
        """Calculate days since last notification sent."""
        if self.last_sent_at:
            return (datetime.utcnow() - self.last_sent_at).days
        return None
    
    def should_send_notification(self) -> bool:
        """Check if notification should be sent based on frequency."""
        if not self.is_active:
            return False
        
        if not self.last_sent_at:
            return True
        
        days_since = self.days_since_last_sent
        if days_since is None:
            return True
        
        if self.frequency == AlertFrequency.IMMEDIATE:
            return True
        elif self.frequency == AlertFrequency.DAILY:
            return days_since >= 1
        elif self.frequency == AlertFrequency.WEEKLY:
            return days_since >= 7
        elif self.frequency == AlertFrequency.MONTHLY:
            return days_since >= 30
        
        return False
    
    def update_trigger_info(self, results_count: int = 0) -> None:
        """Update trigger information."""
        self.last_triggered_at = datetime.utcnow()
        self.trigger_count += 1
        self.last_results_count = results_count
        self.total_results_seen += results_count
    
    def mark_notification_sent(self) -> None:
        """Mark notification as sent."""
        self.last_sent_at = datetime.utcnow()
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert alert to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['is_active'] = self.is_active
        data['days_since_last_trigger'] = self.days_since_last_trigger
        data['days_since_last_sent'] = self.days_since_last_sent
        data['should_send_notification'] = self.should_send_notification()
        
        return data
    
    def __repr__(self) -> str:
        """String representation of alert."""
        return f"<Alert(id={self.id}, name='{self.name}', type='{self.alert_type}', status='{self.status}')>"
