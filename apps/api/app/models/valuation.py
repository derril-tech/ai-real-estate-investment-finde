"""
YieldScout AI - Property Valuation Database Model
Automated Valuation Models (AVM) and market analysis
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class ValuationMethod(str, enum.Enum):
    """Valuation methods."""
    SALES_COMPARISON = "sales_comparison"
    INCOME_CAPITALIZATION = "income_capitalization"
    COST_APPROACH = "cost_approach"
    HYBRID = "hybrid"
    MACHINE_LEARNING = "machine_learning"
    EXPERT_OPINION = "expert_opinion"

class ValuationStatus(str, enum.Enum):
    """Valuation status."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    EXPIRED = "expired"

class Valuation(Base):
    """
    Property valuation model for AVM and market analysis.
    
    Stores automated valuation model results, confidence bands,
    and supporting data for investment decision support.
    """
    
    # Property relationship
    property_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the property being valued"
    )
    
    # Valuation details
    avm_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Automated valuation model price"
    )
    
    band_low = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Lower confidence band"
    )
    
    band_high = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Upper confidence band"
    )
    
    confidence = Column(
        Float,
        nullable=True,
        comment="Confidence score (0-100)"
    )
    
    method = Column(
        Enum(ValuationMethod),
        nullable=False,
        comment="Valuation method used"
    )
    
    status = Column(
        Enum(ValuationStatus),
        default=ValuationStatus.PENDING,
        nullable=False,
        comment="Valuation status"
    )
    
    # Market context
    market_date = Column(
        DateTime(timezone=True),
        nullable=False,
        comment="Date of market analysis"
    )
    
    effective_date = Column(
        DateTime(timezone=True),
        nullable=False,
        comment="Effective date of valuation"
    )
    
    # Comparables used
    comps_used = Column(
        JSONB,
        nullable=True,
        comment="Comparables used in valuation"
    )
    
    comp_count = Column(
        Integer,
        nullable=True,
        comment="Number of comparables used"
    )
    
    # Adjustments and factors
    adjustments = Column(
        JSONB,
        nullable=True,
        comment="Adjustments made in valuation"
    )
    
    market_factors = Column(
        JSONB,
        nullable=True,
        comment="Market factors considered"
    )
    
    # Income approach data
    gross_rent_multiplier = Column(
        Float,
        nullable=True,
        comment="Gross rent multiplier"
    )
    
    cap_rate = Column(
        Float,
        nullable=True,
        comment="Capitalization rate"
    )
    
    noi_estimate = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Net operating income estimate"
    )
    
    # Cost approach data
    land_value = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Land value estimate"
    )
    
    improvement_value = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Improvement value estimate"
    )
    
    depreciation = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Depreciation estimate"
    )
    
    # AI analysis
    ai_analysis = Column(
        JSONB,
        nullable=True,
        comment="AI analysis results"
    )
    
    model_version = Column(
        String(50),
        nullable=True,
        comment="AVM model version used"
    )
    
    # Quality metrics
    data_quality_score = Column(
        Float,
        nullable=True,
        comment="Data quality score (0-100)"
    )
    
    model_accuracy = Column(
        Float,
        nullable=True,
        comment="Model accuracy score (0-100)"
    )
    
    # Citations and evidence
    citations = Column(
        JSONB,
        nullable=True,
        comment="Citations and evidence"
    )
    
    # Metadata
    is_current = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether this is the current valuation"
    )
    
    expires_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When this valuation expires"
    )
    
    # Relationships
    property = relationship("Property", back_populates="valuations")
    
    def __init__(self, **kwargs):
        """Initialize valuation with default values."""
        super().__init__(**kwargs)
        if not self.market_date:
            self.market_date = datetime.utcnow()
        if not self.effective_date:
            self.effective_date = datetime.utcnow()
    
    @property
    def confidence_interval(self) -> Optional[float]:
        """Calculate confidence interval percentage."""
        if self.band_low and self.band_high and self.avm_price and self.avm_price > 0:
            interval = ((self.band_high - self.band_low) / self.avm_price) * 100
            return round(interval, 2)
        return None
    
    @property
    def price_per_sqft(self) -> Optional[float]:
        """Calculate price per square foot."""
        if self.property and self.property.square_feet and self.property.square_feet > 0:
            return float(self.avm_price / self.property.square_feet)
        return None
    
    @property
    def is_expired(self) -> bool:
        """Check if valuation is expired."""
        if self.expires_at:
            return datetime.utcnow() > self.expires_at
        return False
    
    @property
    def days_old(self) -> int:
        """Calculate days since valuation."""
        return (datetime.utcnow() - self.effective_date).days
    
    def calculate_confidence_bands(self, confidence_level: float = 0.95) -> tuple:
        """Calculate confidence bands based on confidence level."""
        if not self.confidence:
            return None, None
        
        # Simple confidence band calculation
        # In practice, this would use statistical methods
        margin = (1 - confidence_level) * self.avm_price
        return self.avm_price - margin, self.avm_price + margin
    
    def update_confidence_bands(self, confidence_level: float = 0.95) -> None:
        """Update confidence bands."""
        low, high = self.calculate_confidence_bands(confidence_level)
        if low and high:
            self.band_low = low
            self.band_high = high
            self.updated_at = datetime.utcnow()
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert valuation to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['confidence_interval'] = self.confidence_interval
        data['price_per_sqft'] = self.price_per_sqft
        data['is_expired'] = self.is_expired
        data['days_old'] = self.days_old
        
        return data
    
    def __repr__(self) -> str:
        """String representation of valuation."""
        return f"<Valuation(id={self.id}, property_id={self.property_id}, price=${self.avm_price}, method='{self.method}')>"
