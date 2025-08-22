"""
YieldScout AI - User Database Model
User authentication, profiles, and organization management
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class UserRole(str, enum.Enum):
    """User roles and permissions."""
    ADMIN = "admin"
    MANAGER = "manager"
    ANALYST = "analyst"
    VIEWER = "viewer"
    GUEST = "guest"

class UserStatus(str, enum.Enum):
    """User account status."""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    PENDING = "pending"
    VERIFIED = "verified"

class SubscriptionPlan(str, enum.Enum):
    """Subscription plan types."""
    FREE = "free"
    BASIC = "basic"
    PROFESSIONAL = "professional"
    ENTERPRISE = "enterprise"
    CUSTOM = "custom"

class User(Base):
    """
    User model for authentication and profile management.
    
    Handles user accounts, authentication, profiles, and organization
    relationships for the YieldScout AI platform.
    """
    
    # Authentication fields
    email = Column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
        comment="User's email address (used for login)"
    )
    
    username = Column(
        String(100),
        unique=True,
        nullable=True,
        index=True,
        comment="Unique username for the user"
    )
    
    hashed_password = Column(
        String(255),
        nullable=False,
        comment="Hashed password for authentication"
    )
    
    # Profile information
    first_name = Column(
        String(100),
        nullable=True,
        comment="User's first name"
    )
    
    last_name = Column(
        String(100),
        nullable=True,
        comment="User's last name"
    )
    
    phone = Column(
        String(20),
        nullable=True,
        comment="User's phone number"
    )
    
    avatar_url = Column(
        String(500),
        nullable=True,
        comment="URL to user's avatar image"
    )
    
    # Account status and role
    role = Column(
        Enum(UserRole),
        default=UserRole.VIEWER,
        nullable=False,
        comment="User's role and permission level"
    )
    
    status = Column(
        Enum(UserStatus),
        default=UserStatus.PENDING,
        nullable=False,
        comment="Current account status"
    )
    
    is_email_verified = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether email has been verified"
    )
    
    is_phone_verified = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether phone has been verified"
    )
    
    # Organization and subscription
    organization_id = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="Organization the user belongs to"
    )
    
    subscription_plan = Column(
        Enum(SubscriptionPlan),
        default=SubscriptionPlan.FREE,
        nullable=False,
        comment="User's subscription plan"
    )
    
    subscription_expires_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When the subscription expires"
    )
    
    # Preferences and settings
    preferences = Column(
        JSONB,
        nullable=True,
        comment="User preferences and settings"
    )
    
    timezone = Column(
        String(50),
        default="UTC",
        nullable=False,
        comment="User's timezone"
    )
    
    language = Column(
        String(10),
        default="en",
        nullable=False,
        comment="User's preferred language"
    )
    
    # Security and authentication
    last_login_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Last login timestamp"
    )
    
    last_login_ip = Column(
        String(45),
        nullable=True,
        comment="IP address of last login"
    )
    
    failed_login_attempts = Column(
        Integer,
        default=0,
        nullable=False,
        comment="Number of failed login attempts"
    )
    
    locked_until = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Account locked until this timestamp"
    )
    
    password_changed_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When password was last changed"
    )
    
    # Two-factor authentication
    two_factor_enabled = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether 2FA is enabled"
    )
    
    two_factor_secret = Column(
        String(255),
        nullable=True,
        comment="2FA secret key"
    )
    
    backup_codes = Column(
        JSONB,
        nullable=True,
        comment="Backup codes for 2FA"
    )
    
    # API and integration
    api_key = Column(
        String(255),
        nullable=True,
        unique=True,
        comment="API key for external integrations"
    )
    
    api_key_expires_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When API key expires"
    )
    
    # Usage tracking
    monthly_api_calls = Column(
        Integer,
        default=0,
        nullable=False,
        comment="API calls used this month"
    )
    
    monthly_api_limit = Column(
        Integer,
        default=1000,
        nullable=False,
        comment="Monthly API call limit"
    )
    
    # Professional information
    job_title = Column(
        String(100),
        nullable=True,
        comment="User's job title"
    )
    
    company = Column(
        String(100),
        nullable=True,
        comment="User's company name"
    )
    
    experience_years = Column(
        Integer,
        nullable=True,
        comment="Years of real estate experience"
    )
    
    license_number = Column(
        String(100),
        nullable=True,
        comment="Real estate license number"
    )
    
    # Notification preferences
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
    
    # Relationships
    # Note: These will be defined when other models are created
    # properties = relationship("Property", back_populates="owner")
    # underwriting_analyses = relationship("Underwriting", back_populates="analyst")
    # alerts = relationship("Alert", back_populates="user")
    
    def __init__(self, **kwargs):
        """Initialize user with default values."""
        super().__init__(**kwargs)
        
        # Generate API key if not provided
        if not self.api_key:
            self.api_key = self._generate_api_key()
    
    def _generate_api_key(self) -> str:
        """Generate a secure API key."""
        return f"ys_{uuid.uuid4().hex}"
    
    @property
    def full_name(self) -> str:
        """Get user's full name."""
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        elif self.first_name:
            return self.first_name
        elif self.username:
            return self.username
        else:
            return self.email
    
    @property
    def is_active(self) -> bool:
        """Check if user account is active."""
        return (
            self.status == UserStatus.ACTIVE and
            not self.is_deleted and
            (self.locked_until is None or self.locked_until < datetime.utcnow())
        )
    
    @property
    def is_subscription_active(self) -> bool:
        """Check if subscription is active."""
        if self.subscription_plan == SubscriptionPlan.FREE:
            return True
        
        return (
            self.subscription_expires_at is None or
            self.subscription_expires_at > datetime.utcnow()
        )
    
    @property
    def api_calls_remaining(self) -> int:
        """Get remaining API calls for the month."""
        return max(0, self.monthly_api_limit - self.monthly_api_calls)
    
    def can_make_api_call(self) -> bool:
        """Check if user can make an API call."""
        return (
            self.is_active and
            self.is_subscription_active and
            self.api_calls_remaining > 0
        )
    
    def record_api_call(self) -> None:
        """Record an API call usage."""
        self.monthly_api_calls += 1
        self.updated_at = datetime.utcnow()
    
    def reset_monthly_usage(self) -> None:
        """Reset monthly usage counters."""
        self.monthly_api_calls = 0
        self.updated_at = datetime.utcnow()
    
    def update_last_login(self, ip_address: str) -> None:
        """Update last login information."""
        self.last_login_at = datetime.utcnow()
        self.last_login_ip = ip_address
        self.failed_login_attempts = 0
        self.locked_until = None
        self.updated_at = datetime.utcnow()
    
    def record_failed_login(self) -> None:
        """Record a failed login attempt."""
        self.failed_login_attempts += 1
        
        # Lock account after 5 failed attempts for 30 minutes
        if self.failed_login_attempts >= 5:
            self.locked_until = datetime.utcnow() + datetime.timedelta(minutes=30)
        
        self.updated_at = datetime.utcnow()
    
    def has_permission(self, required_role: UserRole) -> bool:
        """Check if user has required role permission."""
        role_hierarchy = {
            UserRole.GUEST: 0,
            UserRole.VIEWER: 1,
            UserRole.ANALYST: 2,
            UserRole.MANAGER: 3,
            UserRole.ADMIN: 4
        }
        
        return role_hierarchy.get(self.role, 0) >= role_hierarchy.get(required_role, 0)
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert user to dictionary, optionally including sensitive data."""
        data = super().to_dict()
        
        # Remove sensitive fields unless explicitly requested
        if not include_sensitive:
            sensitive_fields = [
                'hashed_password', 'two_factor_secret', 'backup_codes',
                'api_key', 'failed_login_attempts', 'locked_until'
            ]
            for field in sensitive_fields:
                data.pop(field, None)
        
        return data
    
    def __repr__(self) -> str:
        """String representation of user."""
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"
