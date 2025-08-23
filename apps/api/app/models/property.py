"""
YieldScout AI - Property Database Model
Real estate property data and characteristics
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ARRAY
import enum
import uuid

from app.models.base import Base

class PropertyType(str, enum.Enum):
    """Property types."""
    SINGLE_FAMILY = "single_family"
    MULTI_FAMILY = "multi_family"
    CONDO = "condo"
    TOWNHOUSE = "townhouse"
    COMMERCIAL = "commercial"
    INDUSTRIAL = "industrial"
    LAND = "land"
    MIXED_USE = "mixed_use"
    OTHER = "other"

class PropertyStatus(str, enum.Enum):
    """Property status."""
    ACTIVE = "active"
    PENDING = "pending"
    SOLD = "sold"
    RENTED = "rented"
    OFF_MARKET = "off_market"
    EXPIRED = "expired"
    WITHDRAWN = "withdrawn"

class PropertySource(str, enum.Enum):
    """Property data sources."""
    MLS = "mls"
    ZILLOW = "zillow"
    REDFIN = "redfin"
    MANUAL = "manual"
    API = "api"
    SCRAPED = "scraped"
    PARTNER = "partner"

class Property(Base):
    """
    Property model for real estate data.
    
    Comprehensive property information including location, characteristics,
    financial data, and market information for investment analysis.
    """
    
    # Basic property information
    address = Column(
        String(500),
        nullable=False,
        index=True,
        comment="Full property address"
    )
    
    street_address = Column(
        String(255),
        nullable=False,
        comment="Street address"
    )
    
    city = Column(
        String(100),
        nullable=False,
        index=True,
        comment="City"
    )
    
    state = Column(
        String(2),
        nullable=False,
        index=True,
        comment="State abbreviation"
    )
    
    zip_code = Column(
        String(10),
        nullable=False,
        index=True,
        comment="ZIP code"
    )
    
    county = Column(
        String(100),
        nullable=True,
        comment="County name"
    )
    
    # Location coordinates
    latitude = Column(
        Float,
        nullable=True,
        index=True,
        comment="Property latitude"
    )
    
    longitude = Column(
        Float,
        nullable=True,
        index=True,
        comment="Property longitude"
    )
    
    # Property characteristics
    property_type = Column(
        Enum(PropertyType),
        nullable=False,
        comment="Type of property"
    )
    
    status = Column(
        Enum(PropertyStatus),
        default=PropertyStatus.ACTIVE,
        nullable=False,
        comment="Current property status"
    )
    
    source = Column(
        Enum(PropertySource),
        default=PropertySource.MANUAL,
        nullable=False,
        comment="Data source"
    )
    
    # Physical characteristics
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
        comment="Total square footage"
    )
    
    lot_size = Column(
        Float,
        nullable=True,
        comment="Lot size in square feet"
    )
    
    year_built = Column(
        Integer,
        nullable=True,
        comment="Year the property was built"
    )
    
    year_renovated = Column(
        Integer,
        nullable=True,
        comment="Year of last major renovation"
    )
    
    # Financial information
    list_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Current list price"
    )
    
    sold_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Sold price if applicable"
    )
    
    sold_date = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Date when property was sold"
    )
    
    rent_estimate = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Estimated monthly rent"
    )
    
    rent_estimate_high = Column(
        Numeric(10, 2),
        nullable=True,
        comment="High end of rent estimate"
    )
    
    rent_estimate_low = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Low end of rent estimate"
    )
    
    # Tax and assessment
    tax_assessment = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Tax assessment value"
    )
    
    annual_taxes = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Annual property taxes"
    )
    
    tax_year = Column(
        Integer,
        nullable=True,
        comment="Tax year for assessment"
    )
    
    # Market data
    market_id = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="Associated market ID"
    )
    
    cap_rate = Column(
        Float,
        nullable=True,
        comment="Capitalization rate"
    )
    
    price_per_sqft = Column(
        Numeric(8, 2),
        nullable=True,
        comment="Price per square foot"
    )
    
    rent_per_sqft = Column(
        Numeric(8, 2),
        nullable=True,
        comment="Rent per square foot"
    )
    
    # Property features and amenities
    features = Column(
        JSONB,
        nullable=True,
        comment="Property features and amenities"
    )
    
    amenities = Column(
        ARRAY(String),
        nullable=True,
        comment="List of amenities"
    )
    
    # Property condition and quality
    condition = Column(
        String(50),
        nullable=True,
        comment="Property condition"
    )
    
    quality_grade = Column(
        String(10),
        nullable=True,
        comment="Quality grade (A, B, C, D)"
    )
    
    # Zoning and legal
    zoning = Column(
        String(100),
        nullable=True,
        comment="Zoning classification"
    )
    
    legal_description = Column(
        Text,
        nullable=True,
        comment="Legal description"
    )
    
    # Ownership and listing
    owner_id = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="Property owner ID"
    )
    
    listing_agent_id = Column(
        UUID(as_uuid=True),
        nullable=True,
        index=True,
        comment="Listing agent ID"
    )
    
    listing_date = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Date property was listed"
    )
    
    days_on_market = Column(
        Integer,
        nullable=True,
        comment="Days on market"
    )
    
    # MLS and external data
    mls_id = Column(
        String(100),
        nullable=True,
        unique=True,
        comment="MLS listing ID"
    )
    
    mls_source = Column(
        String(100),
        nullable=True,
        comment="MLS source system"
    )
    
    external_id = Column(
        String(100),
        nullable=True,
        index=True,
        comment="External system ID"
    )
    
    external_url = Column(
        String(500),
        nullable=True,
        comment="External listing URL"
    )
    
    # Images and media
    primary_image_url = Column(
        String(500),
        nullable=True,
        comment="Primary property image URL"
    )
    
    image_urls = Column(
        ARRAY(String),
        nullable=True,
        comment="List of property image URLs"
    )
    
    virtual_tour_url = Column(
        String(500),
        nullable=True,
        comment="Virtual tour URL"
    )
    
    # Market analysis data
    market_data = Column(
        JSONB,
        nullable=True,
        comment="Market analysis data"
    )
    
    comp_data = Column(
        JSONB,
        nullable=True,
        comment="Comparable properties data"
    )
    
    # AI analysis results
    ai_analysis = Column(
        JSONB,
        nullable=True,
        comment="AI-powered analysis results"
    )
    
    investment_score = Column(
        Float,
        nullable=True,
        comment="AI-generated investment score (0-100)"
    )
    
    risk_score = Column(
        Float,
        nullable=True,
        comment="AI-generated risk score (0-100)"
    )
    
    # Property history
    price_history = Column(
        JSONB,
        nullable=True,
        comment="Price history data"
    )
    
    rent_history = Column(
        JSONB,
        nullable=True,
        comment="Rent history data"
    )
    
    # Flags and metadata
    is_featured = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether property is featured"
    )
    
    is_hot = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether property is hot (high demand)"
    )
    
    is_new_listing = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether this is a new listing"
    )
    
    is_foreclosure = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether property is a foreclosure"
    )
    
    is_short_sale = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether property is a short sale"
    )
    
    # Data quality and validation
    data_quality_score = Column(
        Float,
        nullable=True,
        comment="Data quality score (0-100)"
    )
    
    last_data_update = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="Last time data was updated"
    )
    
    data_source_confidence = Column(
        Float,
        nullable=True,
        comment="Confidence in data source (0-100)"
    )
    
    # Relationships
    owner = relationship("User", foreign_keys=[owner_id], back_populates="properties")
    underwritings = relationship("Underwriting", back_populates="property")
    comps = relationship("Comparable", foreign_keys=[Comparable.subject_property_id], back_populates="subject_property")
    valuations = relationship("Valuation", back_populates="property")
    documents = relationship("Document", back_populates="property")
    memos = relationship("Memo", back_populates="property")
    
    def __init__(self, **kwargs):
        """Initialize property with default values."""
        super().__init__(**kwargs)
        
        # Set default status if not provided
        if not self.status:
            self.status = PropertyStatus.ACTIVE
    
    @property
    def full_address(self) -> str:
        """Get full formatted address."""
        parts = [self.street_address, self.city, self.state, self.zip_code]
        return ", ".join(filter(None, parts))
    
    @property
    def is_sold(self) -> bool:
        """Check if property is sold."""
        return self.status == PropertyStatus.SOLD and self.sold_price is not None
    
    @property
    def is_for_sale(self) -> bool:
        """Check if property is for sale."""
        return self.status in [PropertyStatus.ACTIVE, PropertyStatus.PENDING]
    
    @property
    def is_for_rent(self) -> bool:
        """Check if property is for rent."""
        return self.status == PropertyStatus.RENTED
    
    @property
    def price_change_percentage(self) -> Optional[float]:
        """Calculate price change percentage if sold."""
        if self.list_price and self.sold_price and self.list_price > 0:
            return ((self.sold_price - self.list_price) / self.list_price) * 100
        return None
    
    @property
    def cap_rate_calculated(self) -> Optional[float]:
        """Calculate cap rate if we have rent and price data."""
        if self.rent_estimate and self.list_price and self.list_price > 0:
            annual_rent = self.rent_estimate * 12
            return (annual_rent / self.list_price) * 100
        return self.cap_rate
    
    @property
    def price_per_sqft_calculated(self) -> Optional[float]:
        """Calculate price per square foot."""
        if self.list_price and self.square_feet and self.square_feet > 0:
            return float(self.list_price / self.square_feet)
        return float(self.price_per_sqft) if self.price_per_sqft else None
    
    @property
    def rent_per_sqft_calculated(self) -> Optional[float]:
        """Calculate rent per square foot."""
        if self.rent_estimate and self.square_feet and self.square_feet > 0:
            return float(self.rent_estimate / self.square_feet)
        return float(self.rent_per_sqft) if self.rent_per_sqft else None
    
    def update_market_data(self, market_data: dict) -> None:
        """Update market analysis data."""
        self.market_data = market_data
        self.last_data_update = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def update_ai_analysis(self, analysis: dict) -> None:
        """Update AI analysis results."""
        self.ai_analysis = analysis
        self.investment_score = analysis.get('investment_score')
        self.risk_score = analysis.get('risk_score')
        self.updated_at = datetime.utcnow()
    
    def add_image_url(self, image_url: str) -> None:
        """Add an image URL to the property."""
        if not self.image_urls:
            self.image_urls = []
        
        if image_url not in self.image_urls:
            self.image_urls.append(image_url)
            self.updated_at = datetime.utcnow()
    
    def set_primary_image(self, image_url: str) -> None:
        """Set the primary image URL."""
        self.primary_image_url = image_url
        self.add_image_url(image_url)
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert property to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['full_address'] = self.full_address
        data['is_sold'] = self.is_sold
        data['is_for_sale'] = self.is_for_sale
        data['is_for_rent'] = self.is_for_rent
        data['price_change_percentage'] = self.price_change_percentage
        data['cap_rate_calculated'] = self.cap_rate_calculated
        data['price_per_sqft_calculated'] = self.price_per_sqft_calculated
        data['rent_per_sqft_calculated'] = self.rent_per_sqft_calculated
        
        return data
    
    def __repr__(self) -> str:
        """String representation of property."""
        return f"<Property(id={self.id}, address='{self.address}', type='{self.property_type}')>"
