"""
YieldScout AI - Base Database Model
Common fields and functionality for all database models
"""

from datetime import datetime
from typing import Any, Dict, Optional
from sqlalchemy import Column, DateTime, String, Boolean, Text
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.dialects.postgresql import UUID
import uuid
import structlog

# Setup logging
logger = structlog.get_logger()

class Base(DeclarativeBase):
    """
    Base class for all database models.
    
    Provides common fields and functionality including:
    - UUID primary keys
    - Timestamps (created_at, updated_at)
    - Soft delete support
    - Audit trail fields
    - Common utility methods
    """
    
    @declared_attr
    def __tablename__(cls) -> str:
        """
        Generate table name from class name.
        
        Converts CamelCase class names to snake_case table names.
        Example: PropertyModel -> property_model
        """
        import re
        name = re.sub('(?!^)([A-Z][a-z]+)', r'_\1', cls.__name__)
        return name.lower()
    
    # Primary key - UUID
    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
        nullable=False,
        comment="Unique identifier for the record"
    )
    
    # Timestamps
    created_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        nullable=False,
        comment="Timestamp when the record was created"
    )
    
    updated_at = Column(
        DateTime(timezone=True),
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
        comment="Timestamp when the record was last updated"
    )
    
    # Soft delete support
    is_deleted = Column(
        Boolean,
        default=False,
        nullable=False,
        index=True,
        comment="Soft delete flag - True if record is deleted"
    )
    
    deleted_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Timestamp when the record was soft deleted"
    )
    
    # Audit trail
    created_by = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="User ID who created the record"
    )
    
    updated_by = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="User ID who last updated the record"
    )
    
    deleted_by = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="User ID who soft deleted the record"
    )
    
    # Metadata and notes
    notes = Column(
        Text,
        nullable=True,
        comment="Additional notes or comments about the record"
    )
    
    # Version control for optimistic locking
    version = Column(
        String(50),
        nullable=True,
        comment="Version identifier for optimistic locking"
    )
    
    def __init__(self, **kwargs: Any) -> None:
        """
        Initialize the model with default values.
        
        Args:
            **kwargs: Additional fields to set during initialization
        """
        super().__init__(**kwargs)
        
        # Set default timestamps if not provided
        if not self.created_at:
            self.created_at = datetime.utcnow()
        if not self.updated_at:
            self.updated_at = datetime.utcnow()
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert model instance to dictionary.
        
        Returns:
            Dictionary representation of the model
        """
        result = {}
        for column in self.__table__.columns:
            value = getattr(self, column.name)
            if isinstance(value, datetime):
                result[column.name] = value.isoformat()
            elif isinstance(value, uuid.UUID):
                result[column.name] = str(value)
            else:
                result[column.name] = value
        return result
    
    def update(self, **kwargs: Any) -> None:
        """
        Update model fields and set updated_at timestamp.
        
        Args:
            **kwargs: Fields to update
        """
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        
        self.updated_at = datetime.utcnow()
    
    def soft_delete(self, deleted_by: Optional[uuid.UUID] = None) -> None:
        """
        Soft delete the record.
        
        Args:
            deleted_by: User ID performing the deletion
        """
        self.is_deleted = True
        self.deleted_at = datetime.utcnow()
        self.deleted_by = deleted_by
        self.updated_at = datetime.utcnow()
        
        logger.info(
            "Record soft deleted",
            table=self.__tablename__,
            record_id=str(self.id),
            deleted_by=str(deleted_by) if deleted_by else None
        )
    
    def restore(self, restored_by: Optional[uuid.UUID] = None) -> None:
        """
        Restore a soft-deleted record.
        
        Args:
            restored_by: User ID performing the restoration
        """
        self.is_deleted = False
        self.deleted_at = None
        self.deleted_by = None
        self.updated_by = restored_by
        self.updated_at = datetime.utcnow()
        
        logger.info(
            "Record restored",
            table=self.__tablename__,
            record_id=str(self.id),
            restored_by=str(restored_by) if restored_by else None
        )
    
    def is_active(self) -> bool:
        """
        Check if the record is active (not soft deleted).
        
        Returns:
            True if record is active, False if soft deleted
        """
        return not self.is_deleted
    
    def get_audit_info(self) -> Dict[str, Any]:
        """
        Get audit trail information.
        
        Returns:
            Dictionary with audit trail data
        """
        return {
            "created_at": self.created_at,
            "created_by": str(self.created_by) if self.created_by else None,
            "updated_at": self.updated_at,
            "updated_by": str(self.updated_by) if self.updated_by else None,
            "deleted_at": self.deleted_at,
            "deleted_by": str(self.deleted_by) if self.deleted_by else None,
            "version": self.version
        }
    
    def __repr__(self) -> str:
        """
        String representation of the model.
        
        Returns:
            String representation with class name and ID
        """
        return f"<{self.__class__.__name__}(id={self.id})>"
    
    def __eq__(self, other: Any) -> bool:
        """
        Equality comparison based on ID.
        
        Args:
            other: Object to compare with
            
        Returns:
            True if objects have the same ID and type
        """
        if not isinstance(other, self.__class__):
            return False
        return self.id == other.id
    
    def __hash__(self) -> int:
        """
        Hash based on ID.
        
        Returns:
            Hash value for the model instance
        """
        return hash(self.id)
