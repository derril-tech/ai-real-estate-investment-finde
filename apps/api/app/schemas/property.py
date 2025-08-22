"""
YieldScout AI - Property Pydantic Schemas
Request and response models for property API endpoints
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, validator
from decimal import Decimal
import uuid

from app.models.property import PropertyType, PropertyStatus, PropertySource

# Base Property Schema
class PropertyBase(BaseModel):
    """Base property schema with common fields."""
    
    address: str = Field(..., description="Full property address")
    street_address: str = Field(..., description="Street address")
    city: str = Field(..., description="City")
    state: str = Field(..., min_length=2, max_length=2, description="State abbreviation")
    zip_code: str = Field(..., description="ZIP code")
    county: Optional[str] = Field(None, description="County name")
    
    # Location coordinates
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="Property latitude")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="Property longitude")
    
    # Property characteristics
    property_type: PropertyType = Field(..., description="Type of property")
    status: PropertyStatus = Field(PropertyStatus.ACTIVE, description="Current property status")
    source: PropertySource = Field(PropertySource.MANUAL, description="Data source")
    
    # Physical characteristics
    bedrooms: Optional[int] = Field(None, ge=0, description="Number of bedrooms")
    bathrooms: Optional[float] = Field(None, ge=0, description="Number of bathrooms")
    square_feet: Optional[int] = Field(None, ge=0, description="Total square footage")
    lot_size: Optional[float] = Field(None, ge=0, description="Lot size in square feet")
    year_built: Optional[int] = Field(None, ge=1800, le=2100, description="Year the property was built")
    year_renovated: Optional[int] = Field(None, ge=1800, le=2100, description="Year of last major renovation")
    
    # Financial information
    list_price: Optional[Decimal] = Field(None, ge=0, description="Current list price")
    sold_price: Optional[Decimal] = Field(None, ge=0, description="Sold price if applicable")
    sold_date: Optional[datetime] = Field(None, description="Date when property was sold")
    rent_estimate: Optional[Decimal] = Field(None, ge=0, description="Estimated monthly rent")
    rent_estimate_high: Optional[Decimal] = Field(None, ge=0, description="High end of rent estimate")
    rent_estimate_low: Optional[Decimal] = Field(None, ge=0, description="Low end of rent estimate")
    
    # Tax and assessment
    tax_assessment: Optional[Decimal] = Field(None, ge=0, description="Tax assessment value")
    annual_taxes: Optional[Decimal] = Field(None, ge=0, description="Annual property taxes")
    tax_year: Optional[int] = Field(None, ge=2000, le=2100, description="Tax year for assessment")
    
    # Market data
    market_id: Optional[uuid.UUID] = Field(None, description="Associated market ID")
    cap_rate: Optional[float] = Field(None, ge=0, le=100, description="Capitalization rate")
    price_per_sqft: Optional[Decimal] = Field(None, ge=0, description="Price per square foot")
    rent_per_sqft: Optional[Decimal] = Field(None, ge=0, description="Rent per square foot")
    
    # Property features and amenities
    features: Optional[Dict[str, Any]] = Field(None, description="Property features and amenities")
    amenities: Optional[List[str]] = Field(None, description="List of amenities")
    
    # Property condition and quality
    condition: Optional[str] = Field(None, max_length=50, description="Property condition")
    quality_grade: Optional[str] = Field(None, max_length=10, description="Quality grade (A, B, C, D)")
    
    # Zoning and legal
    zoning: Optional[str] = Field(None, max_length=100, description="Zoning classification")
    legal_description: Optional[str] = Field(None, description="Legal description")
    
    # Ownership and listing
    owner_id: Optional[uuid.UUID] = Field(None, description="Property owner ID")
    listing_agent_id: Optional[uuid.UUID] = Field(None, description="Listing agent ID")
    listing_date: Optional[datetime] = Field(None, description="Date property was listed")
    days_on_market: Optional[int] = Field(None, ge=0, description="Days on market")
    
    # MLS and external data
    mls_id: Optional[str] = Field(None, max_length=100, description="MLS listing ID")
    mls_source: Optional[str] = Field(None, max_length=100, description="MLS source system")
    external_id: Optional[str] = Field(None, max_length=100, description="External system ID")
    external_url: Optional[str] = Field(None, max_length=500, description="External listing URL")
    
    # Images and media
    primary_image_url: Optional[str] = Field(None, max_length=500, description="Primary property image URL")
    image_urls: Optional[List[str]] = Field(None, description="List of property image URLs")
    virtual_tour_url: Optional[str] = Field(None, max_length=500, description="Virtual tour URL")
    
    # Flags and metadata
    is_featured: bool = Field(False, description="Whether property is featured")
    is_hot: bool = Field(False, description="Whether property is hot (high demand)")
    is_new_listing: bool = Field(False, description="Whether this is a new listing")
    is_foreclosure: bool = Field(False, description="Whether property is a foreclosure")
    is_short_sale: bool = Field(False, description="Whether property is a short sale")
    
    # Notes
    notes: Optional[str] = Field(None, description="Additional notes or comments")

# Create Property Schema
class PropertyCreate(PropertyBase):
    """Schema for creating a new property."""
    
    @validator('sold_date')
    def validate_sold_date(cls, v, values):
        """Validate sold date is not in the future."""
        if v and v > datetime.utcnow():
            raise ValueError("Sold date cannot be in the future")
        return v
    
    @validator('year_renovated')
    def validate_renovation_year(cls, v, values):
        """Validate renovation year is after build year."""
        year_built = values.get('year_built')
        if v and year_built and v < year_built:
            raise ValueError("Renovation year cannot be before build year")
        return v
    
    @validator('rent_estimate_high')
    def validate_rent_estimates(cls, v, values):
        """Validate rent estimate ranges."""
        rent_estimate = values.get('rent_estimate')
        rent_estimate_low = values.get('rent_estimate_low')
        
        if v and rent_estimate and v < rent_estimate:
            raise ValueError("High rent estimate cannot be less than base rent estimate")
        
        if v and rent_estimate_low and v < rent_estimate_low:
            raise ValueError("High rent estimate cannot be less than low rent estimate")
        
        return v

# Update Property Schema
class PropertyUpdate(BaseModel):
    """Schema for updating an existing property."""
    
    address: Optional[str] = Field(None, description="Full property address")
    street_address: Optional[str] = Field(None, description="Street address")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, min_length=2, max_length=2, description="State abbreviation")
    zip_code: Optional[str] = Field(None, description="ZIP code")
    county: Optional[str] = Field(None, description="County name")
    
    # Location coordinates
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="Property latitude")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="Property longitude")
    
    # Property characteristics
    property_type: Optional[PropertyType] = Field(None, description="Type of property")
    status: Optional[PropertyStatus] = Field(None, description="Current property status")
    source: Optional[PropertySource] = Field(None, description="Data source")
    
    # Physical characteristics
    bedrooms: Optional[int] = Field(None, ge=0, description="Number of bedrooms")
    bathrooms: Optional[float] = Field(None, ge=0, description="Number of bathrooms")
    square_feet: Optional[int] = Field(None, ge=0, description="Total square footage")
    lot_size: Optional[float] = Field(None, ge=0, description="Lot size in square feet")
    year_built: Optional[int] = Field(None, ge=1800, le=2100, description="Year the property was built")
    year_renovated: Optional[int] = Field(None, ge=1800, le=2100, description="Year of last major renovation")
    
    # Financial information
    list_price: Optional[Decimal] = Field(None, ge=0, description="Current list price")
    sold_price: Optional[Decimal] = Field(None, ge=0, description="Sold price if applicable")
    sold_date: Optional[datetime] = Field(None, description="Date when property was sold")
    rent_estimate: Optional[Decimal] = Field(None, ge=0, description="Estimated monthly rent")
    rent_estimate_high: Optional[Decimal] = Field(None, ge=0, description="High end of rent estimate")
    rent_estimate_low: Optional[Decimal] = Field(None, ge=0, description="Low end of rent estimate")
    
    # Tax and assessment
    tax_assessment: Optional[Decimal] = Field(None, ge=0, description="Tax assessment value")
    annual_taxes: Optional[Decimal] = Field(None, ge=0, description="Annual property taxes")
    tax_year: Optional[int] = Field(None, ge=2000, le=2100, description="Tax year for assessment")
    
    # Market data
    market_id: Optional[uuid.UUID] = Field(None, description="Associated market ID")
    cap_rate: Optional[float] = Field(None, ge=0, le=100, description="Capitalization rate")
    price_per_sqft: Optional[Decimal] = Field(None, ge=0, description="Price per square foot")
    rent_per_sqft: Optional[Decimal] = Field(None, ge=0, description="Rent per square foot")
    
    # Property features and amenities
    features: Optional[Dict[str, Any]] = Field(None, description="Property features and amenities")
    amenities: Optional[List[str]] = Field(None, description="List of amenities")
    
    # Property condition and quality
    condition: Optional[str] = Field(None, max_length=50, description="Property condition")
    quality_grade: Optional[str] = Field(None, max_length=10, description="Quality grade (A, B, C, D)")
    
    # Zoning and legal
    zoning: Optional[str] = Field(None, max_length=100, description="Zoning classification")
    legal_description: Optional[str] = Field(None, description="Legal description")
    
    # Ownership and listing
    owner_id: Optional[uuid.UUID] = Field(None, description="Property owner ID")
    listing_agent_id: Optional[uuid.UUID] = Field(None, description="Listing agent ID")
    listing_date: Optional[datetime] = Field(None, description="Date property was listed")
    days_on_market: Optional[int] = Field(None, ge=0, description="Days on market")
    
    # MLS and external data
    mls_id: Optional[str] = Field(None, max_length=100, description="MLS listing ID")
    mls_source: Optional[str] = Field(None, max_length=100, description="MLS source system")
    external_id: Optional[str] = Field(None, max_length=100, description="External system ID")
    external_url: Optional[str] = Field(None, max_length=500, description="External listing URL")
    
    # Images and media
    primary_image_url: Optional[str] = Field(None, max_length=500, description="Primary property image URL")
    image_urls: Optional[List[str]] = Field(None, description="List of property image URLs")
    virtual_tour_url: Optional[str] = Field(None, max_length=500, description="Virtual tour URL")
    
    # Flags and metadata
    is_featured: Optional[bool] = Field(None, description="Whether property is featured")
    is_hot: Optional[bool] = Field(None, description="Whether property is hot (high demand)")
    is_new_listing: Optional[bool] = Field(None, description="Whether this is a new listing")
    is_foreclosure: Optional[bool] = Field(None, description="Whether property is a foreclosure")
    is_short_sale: Optional[bool] = Field(None, description="Whether property is a short sale")
    
    # Notes
    notes: Optional[str] = Field(None, description="Additional notes or comments")

# Property Response Schema
class PropertyResponse(PropertyBase):
    """Schema for property response data."""
    
    id: uuid.UUID = Field(..., description="Property ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    # Calculated fields
    full_address: str = Field(..., description="Full formatted address")
    is_sold: bool = Field(..., description="Whether property is sold")
    is_for_sale: bool = Field(..., description="Whether property is for sale")
    is_for_rent: bool = Field(..., description="Whether property is for rent")
    price_change_percentage: Optional[float] = Field(None, description="Price change percentage if sold")
    cap_rate_calculated: Optional[float] = Field(None, description="Calculated cap rate")
    price_per_sqft_calculated: Optional[float] = Field(None, description="Calculated price per square foot")
    rent_per_sqft_calculated: Optional[float] = Field(None, description="Calculated rent per square foot")
    
    # Market analysis data
    market_data: Optional[Dict[str, Any]] = Field(None, description="Market analysis data")
    comp_data: Optional[Dict[str, Any]] = Field(None, description="Comparable properties data")
    
    # AI analysis results
    ai_analysis: Optional[Dict[str, Any]] = Field(None, description="AI-powered analysis results")
    investment_score: Optional[float] = Field(None, ge=0, le=100, description="AI-generated investment score")
    risk_score: Optional[float] = Field(None, ge=0, le=100, description="AI-generated risk score")
    
    # Property history
    price_history: Optional[Dict[str, Any]] = Field(None, description="Price history data")
    rent_history: Optional[Dict[str, Any]] = Field(None, description="Rent history data")
    
    # Data quality and validation
    data_quality_score: Optional[float] = Field(None, ge=0, le=100, description="Data quality score")
    last_data_update: Optional[datetime] = Field(None, description="Last time data was updated")
    data_source_confidence: Optional[float] = Field(None, ge=0, le=100, description="Confidence in data source")
    
    # Audit trail
    created_by: Optional[uuid.UUID] = Field(None, description="User who created the property")
    updated_by: Optional[uuid.UUID] = Field(None, description="User who last updated the property")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v),
            Decimal: lambda v: float(v)
        }

# Property Search Filters Schema
class PropertySearchFilters(BaseModel):
    """Schema for property search filters."""
    
    location: Optional[str] = Field(None, description="Address, city, or coordinates")
    property_type: Optional[PropertyType] = Field(None, description="Property type filter")
    price_min: Optional[Decimal] = Field(None, ge=0, description="Minimum price")
    price_max: Optional[Decimal] = Field(None, ge=0, description="Maximum price")
    sqft_min: Optional[int] = Field(None, ge=0, description="Minimum square footage")
    sqft_max: Optional[int] = Field(None, ge=0, description="Maximum square footage")
    beds_min: Optional[int] = Field(None, ge=0, description="Minimum bedrooms")
    beds_max: Optional[int] = Field(None, ge=0, description="Maximum bedrooms")
    baths_min: Optional[float] = Field(None, ge=0, description="Minimum bathrooms")
    baths_max: Optional[float] = Field(None, ge=0, description="Maximum bathrooms")
    cap_rate_min: Optional[float] = Field(None, ge=0, le=100, description="Minimum cap rate")
    cap_rate_max: Optional[float] = Field(None, ge=0, le=100, description="Maximum cap rate")
    dscr_min: Optional[float] = Field(None, ge=0, description="Minimum DSCR")
    radius: Optional[float] = Field(None, ge=0, description="Search radius in miles")
    status: Optional[PropertyStatus] = Field(None, description="Property status filter")
    is_featured: Optional[bool] = Field(None, description="Featured properties only")
    is_hot: Optional[bool] = Field(None, description="Hot properties only")
    is_new_listing: Optional[bool] = Field(None, description="New listings only")
    is_foreclosure: Optional[bool] = Field(None, description="Foreclosure properties only")
    is_short_sale: Optional[bool] = Field(None, description="Short sale properties only")
    year_built_min: Optional[int] = Field(None, ge=1800, le=2100, description="Minimum year built")
    year_built_max: Optional[int] = Field(None, ge=1800, le=2100, description="Maximum year built")
    market_id: Optional[uuid.UUID] = Field(None, description="Market ID filter")
    
    @validator('price_max')
    def validate_price_range(cls, v, values):
        """Validate price range."""
        price_min = values.get('price_min')
        if v and price_min and v < price_min:
            raise ValueError("Maximum price cannot be less than minimum price")
        return v
    
    @validator('sqft_max')
    def validate_sqft_range(cls, v, values):
        """Validate square footage range."""
        sqft_min = values.get('sqft_min')
        if v and sqft_min and v < sqft_min:
            raise ValueError("Maximum square footage cannot be less than minimum")
        return v
    
    @validator('beds_max')
    def validate_beds_range(cls, v, values):
        """Validate bedrooms range."""
        beds_min = values.get('beds_min')
        if v and beds_min and v < beds_min:
            raise ValueError("Maximum bedrooms cannot be less than minimum")
        return v
    
    @validator('baths_max')
    def validate_baths_range(cls, v, values):
        """Validate bathrooms range."""
        baths_min = values.get('baths_min')
        if v and baths_min and v < baths_min:
            raise ValueError("Maximum bathrooms cannot be less than minimum")
        return v
    
    @validator('cap_rate_max')
    def validate_cap_rate_range(cls, v, values):
        """Validate cap rate range."""
        cap_rate_min = values.get('cap_rate_min')
        if v and cap_rate_min and v < cap_rate_min:
            raise ValueError("Maximum cap rate cannot be less than minimum")
        return v
    
    @validator('year_built_max')
    def validate_year_built_range(cls, v, values):
        """Validate year built range."""
        year_built_min = values.get('year_built_min')
        if v and year_built_min and v < year_built_min:
            raise ValueError("Maximum year built cannot be less than minimum")
        return v

# Property Search Response Schema
class PropertySearchResponse(BaseModel):
    """Schema for property search response."""
    
    properties: List[PropertyResponse] = Field(..., description="List of properties")
    total_count: int = Field(..., description="Total number of properties matching filters")
    page: int = Field(..., description="Current page number")
    limit: int = Field(..., description="Number of properties per page")
    total_pages: int = Field(..., description="Total number of pages")
    has_next: bool = Field(..., description="Whether there are more pages")
    has_prev: bool = Field(..., description="Whether there are previous pages")
    
    # Search metadata
    search_filters: PropertySearchFilters = Field(..., description="Applied search filters")
    search_duration_ms: float = Field(..., description="Search execution time in milliseconds")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True

# Property Summary Schema (for lists)
class PropertySummary(BaseModel):
    """Schema for property summary in lists."""
    
    id: uuid.UUID = Field(..., description="Property ID")
    address: str = Field(..., description="Property address")
    city: str = Field(..., description="City")
    state: str = Field(..., description="State")
    property_type: PropertyType = Field(..., description="Property type")
    status: PropertyStatus = Field(..., description="Property status")
    
    # Key metrics
    list_price: Optional[Decimal] = Field(None, description="List price")
    rent_estimate: Optional[Decimal] = Field(None, description="Rent estimate")
    cap_rate: Optional[float] = Field(None, description="Cap rate")
    investment_score: Optional[float] = Field(None, description="Investment score")
    
    # Physical characteristics
    bedrooms: Optional[int] = Field(None, description="Bedrooms")
    bathrooms: Optional[float] = Field(None, description="Bathrooms")
    square_feet: Optional[int] = Field(None, description="Square footage")
    
    # Images
    primary_image_url: Optional[str] = Field(None, description="Primary image URL")
    
    # Flags
    is_featured: bool = Field(..., description="Whether property is featured")
    is_hot: bool = Field(..., description="Whether property is hot")
    is_new_listing: bool = Field(..., description="Whether property is new listing")
    
    # Timestamps
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v),
            Decimal: lambda v: float(v)
        }
