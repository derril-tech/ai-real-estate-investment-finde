"""
YieldScout AI - Comparable Property Database Model
Comparable properties for AVM and market analysis
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class ComparableType(str, enum.Enum):
    """Types of comparable properties."""
    SALE = "sale"
    RENTAL = "rental"
    LISTING = "listing"
    OFF_MARKET = "off_market"

class Comparable(Base):
    """
    Comparable property model for AVM and market analysis.
    
    Stores comparable properties used for automated valuation models,
    market analysis, and investment decision support.
    """
    
    # Relationship to subject property
    subject_property_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the subject property being compared"
    )
    
    # Comparable property details
    comp_property_id = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="ID of the comparable property (if in our database)"
    )
    
    # Comparable property address (if not in our database)
    comp_address = Column(
        String(500),
        nullable=True,
        comment="Address of comparable property"
    )
    
    comp_street_address = Column(
        String(255),
        nullable=True,
        comment="Street address of comparable"
    )
    
    comp_city = Column(
        String(100),
        nullable=True,
        comment="City of comparable"
    )
    
    comp_state = Column(
        String(2),
        nullable=True,
        comment="State of comparable"
    )
    
    comp_zip_code = Column(
        String(10),
        nullable=True,
        comment="ZIP code of comparable"
    )
    
    # Location and distance
    latitude = Column(
        Float,
        nullable=True,
        comment="Latitude of comparable property"
    )
    
    longitude = Column(
        Float,
        nullable=True,
        comment="Longitude of comparable property"
    )
    
    distance_meters = Column(
        Float,
        nullable=True,
        comment="Distance from subject property in meters"
    )
    
    # Comparable type and status
    comp_type = Column(
        Enum(ComparableType),
        nullable=False,
        comment="Type of comparable (sale, rental, listing)"
    )
    
    # Financial data
    sale_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Sale price of comparable"
    )
    
    sale_date = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Date of sale"
    )
    
    list_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="List price of comparable"
    )
    
    rent_amount = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Rental amount (monthly)"
    )
    
    # Property characteristics
    bedrooms = Column(
        Integer,
        nullable=True,
        comment="Number of bedrooms"
    )
    
    bathrooms = Column(
        Float,
        nullable=True,
        comment="Number of bathrooms"
    )
    
    square_feet = Column(
        Integer,
        nullable=True,
        comment="Square footage"
    )
    
    lot_size = Column(
        Float,
        nullable=True,
        comment="Lot size in square feet"
    )
    
    year_built = Column(
        Integer,
        nullable=True,
        comment="Year built"
    )
    
    # Analysis results
    similarity_score = Column(
        Float,
        nullable=True,
        comment="Similarity score (0-100)"
    )
    
    adjustments = Column(
        JSONB,
        nullable=True,
        comment="Adjustments made for differences"
    )
    
    adjusted_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Price after adjustments"
    )
    
    confidence_score = Column(
        Float,
        nullable=True,
        comment="Confidence in this comparable (0-100)"
    )
    
    # Evidence and citations
    evidence = Column(
        JSONB,
        nullable=True,
        comment="Evidence supporting this comparable"
    )
    
    data_source = Column(
        String(100),
        nullable=True,
        comment="Source of comparable data"
    )
    
    # AI analysis
    ai_analysis = Column(
        JSONB,
        nullable=True,
        comment="AI analysis of this comparable"
    )
    
    # Metadata
    is_primary = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether this is a primary comparable"
    )
    
    weight = Column(
        Float,
        default=1.0,
        nullable=False,
        comment="Weight in AVM calculation"
    )
    
    # Relationships
    subject_property = relationship("Property", foreign_keys=[subject_property_id])
    comp_property = relationship("Property", foreign_keys=[comp_property_id])
    
    def __init__(self, **kwargs):
        """Initialize comparable with default values."""
        super().__init__(**kwargs)
    
    @property
    def full_address(self) -> str:
        """Get full formatted address."""
        if self.comp_property:
            return self.comp_property.full_address
        parts = [self.comp_street_address, self.comp_city, self.comp_state, self.comp_zip_code]
        return ", ".join(filter(None, parts))
    
    @property
    def price_per_sqft(self) -> Optional[float]:
        """Calculate price per square foot."""
        price = self.sale_price or self.list_price
        if price and self.square_feet and self.square_feet > 0:
            return float(price / self.square_feet)
        return None
    
    @property
    def days_since_sale(self) -> Optional[int]:
        """Calculate days since sale."""
        if self.sale_date:
            return (datetime.utcnow() - self.sale_date).days
        return None
    
    def calculate_adjustments(self, subject_property) -> dict:
        """Calculate adjustments for differences from subject property."""
        adjustments = {}
        
        # Size adjustments
        if subject_property.square_feet and self.square_feet:
            size_diff = subject_property.square_feet - self.square_feet
            adjustments['size'] = size_diff
        
        # Bedroom adjustments
        if subject_property.bedrooms and self.bedrooms:
            bedroom_diff = subject_property.bedrooms - self.bedrooms
            adjustments['bedrooms'] = bedroom_diff
        
        # Bathroom adjustments
        if subject_property.bathrooms and self.bathrooms:
            bathroom_diff = subject_property.bathrooms - self.bathrooms
            adjustments['bathrooms'] = bathroom_diff
        
        # Year built adjustments
        if subject_property.year_built and self.year_built:
            year_diff = subject_property.year_built - self.year_built
            adjustments['year_built'] = year_diff
        
        return adjustments
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert comparable to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['full_address'] = self.full_address
        data['price_per_sqft'] = self.price_per_sqft
        data['days_since_sale'] = self.days_since_sale
        
        return data
    
    def __repr__(self) -> str:
        """String representation of comparable."""
        return f"<Comparable(id={self.id}, subject_id={self.subject_property_id}, comp_address='{self.full_address}')>"
