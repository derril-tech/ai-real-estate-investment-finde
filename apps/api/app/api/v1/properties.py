"""
YieldScout AI - Properties API Routes
Property search, details, and management endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
import structlog

from app.core.database import get_db
from app.core.logging import log_request, log_response
from app.schemas.property import PropertyResponse, PropertySearchResponse, PropertyCreate
from app.services.property import PropertyService

# Setup logging
logger = structlog.get_logger()

# Create router
router = APIRouter()

@router.get("/search", response_model=PropertySearchResponse)
async def search_properties(
    location: Optional[str] = Query(None, description="Address, city, or coordinates"),
    property_type: Optional[str] = Query(None, description="Property type filter"),
    price_min: Optional[float] = Query(None, description="Minimum price"),
    price_max: Optional[float] = Query(None, description="Maximum price"),
    sqft_min: Optional[int] = Query(None, description="Minimum square footage"),
    sqft_max: Optional[int] = Query(None, description="Maximum square footage"),
    beds_min: Optional[int] = Query(None, description="Minimum bedrooms"),
    beds_max: Optional[int] = Query(None, description="Maximum bedrooms"),
    baths_min: Optional[float] = Query(None, description="Minimum bathrooms"),
    baths_max: Optional[float] = Query(None, description="Maximum bathrooms"),
    cap_rate_min: Optional[float] = Query(None, description="Minimum cap rate"),
    cap_rate_max: Optional[float] = Query(None, description="Maximum cap rate"),
    dscr_min: Optional[float] = Query(None, description="Minimum DSCR"),
    radius: Optional[float] = Query(None, description="Search radius in miles"),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(20, ge=1, le=100, description="Results per page"),
    db: AsyncSession = Depends(get_db)
):
    """
    Search for properties with advanced filtering and geospatial queries.
    
    This endpoint supports comprehensive property search with multiple filters
    including location, price range, property characteristics, and financial metrics.
    """
    try:
        # Log request
        log_request(
            request_id="search_properties",
            method="GET",
            path="/api/v1/properties/search",
            filters={
                "location": location,
                "property_type": property_type,
                "price_range": f"{price_min}-{price_max}" if price_min or price_max else None,
                "page": page,
                "limit": limit
            }
        )
        
        # Create property service
        property_service = PropertyService(db)
        
        # Build search filters
        filters = {
            "location": location,
            "property_type": property_type,
            "price_min": price_min,
            "price_max": price_max,
            "sqft_min": sqft_min,
            "sqft_max": sqft_max,
            "beds_min": beds_min,
            "beds_max": beds_max,
            "baths_min": baths_min,
            "baths_max": baths_max,
            "cap_rate_min": cap_rate_min,
            "cap_rate_max": cap_rate_max,
            "dscr_min": dscr_min,
            "radius": radius,
        }
        
        # Remove None values
        filters = {k: v for k, v in filters.items() if v is not None}
        
        # Search properties
        result = await property_service.search_properties(
            filters=filters,
            page=page,
            limit=limit
        )
        
        # Log response
        log_response(
            request_id="search_properties",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            results_count=len(result.properties)
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Property search failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to search properties"
        )

@router.get("/{property_id}", response_model=PropertyResponse)
async def get_property(
    property_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Get detailed property information by ID.
    
    Returns comprehensive property details including images, features,
    tax assessment, and other relevant information.
    """
    try:
        # Log request
        log_request(
            request_id="get_property",
            method="GET",
            path=f"/api/v1/properties/{property_id}",
            property_id=property_id
        )
        
        # Create property service
        property_service = PropertyService(db)
        
        # Get property details
        property_data = await property_service.get_property_by_id(property_id)
        
        if not property_data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Property not found"
            )
        
        # Log response
        log_response(
            request_id="get_property",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            property_id=property_id
        )
        
        return property_data
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get property {property_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve property"
        )

@router.post("/", response_model=PropertyResponse, status_code=status.HTTP_201_CREATED)
async def create_property(
    property_data: PropertyCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new property listing.
    
    This endpoint allows users to add new properties to the system,
    either from manual entry or external data sources.
    """
    try:
        # Log request
        log_request(
            request_id="create_property",
            method="POST",
            path="/api/v1/properties/",
            property_address=property_data.address
        )
        
        # Create property service
        property_service = PropertyService(db)
        
        # Create property
        new_property = await property_service.create_property(property_data)
        
        # Log response
        log_response(
            request_id="create_property",
            status_code=201,
            duration_ms=0,  # TODO: Add actual timing
            property_id=new_property.id
        )
        
        return new_property
        
    except Exception as e:
        logger.error(f"Failed to create property: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create property"
        )

@router.get("/{property_id}/comps", response_model=dict)
async def get_property_comps(
    property_id: str,
    radius_miles: float = Query(1.0, description="Search radius in miles"),
    max_comps: int = Query(10, ge=1, le=50, description="Maximum number of comps"),
    property_types: Optional[List[str]] = Query(None, description="Property types to include"),
    sold_within_months: int = Query(12, description="Sold within months"),
    similar_sqft: bool = Query(True, description="Require similar square footage"),
    db: AsyncSession = Depends(get_db)
):
    """
    Generate comparable properties analysis for a given property.
    
    This endpoint performs comprehensive comparable analysis including
    distance-based search, similarity scoring, and adjustment calculations.
    """
    try:
        # Log request
        log_request(
            request_id="get_property_comps",
            method="GET",
            path=f"/api/v1/properties/{property_id}/comps",
            property_id=property_id,
            radius_miles=radius_miles,
            max_comps=max_comps
        )
        
        # Create property service
        property_service = PropertyService(db)
        
        # Get comparable properties
        comps_analysis = await property_service.get_comparable_properties(
            property_id=property_id,
            radius_miles=radius_miles,
            max_comps=max_comps,
            property_types=property_types,
            sold_within_months=sold_within_months,
            similar_sqft=similar_sqft
        )
        
        # Log response
        log_response(
            request_id="get_property_comps",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            property_id=property_id,
            comps_count=len(comps_analysis.get("comps", []))
        )
        
        return comps_analysis
        
    except Exception as e:
        logger.error(f"Failed to get comps for property {property_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate comparable analysis"
        )

@router.get("/{property_id}/valuation", response_model=dict)
async def get_property_valuation(
    property_id: str,
    method: Optional[str] = Query("hybrid", description="Valuation method"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get property valuation using AI-powered AVM.
    
    Returns automated valuation model results with confidence bands
    and supporting analysis.
    """
    try:
        # Log request
        log_request(
            request_id="get_property_valuation",
            method="GET",
            path=f"/api/v1/properties/{property_id}/valuation",
            property_id=property_id,
            method=method
        )
        
        # Create property service
        property_service = PropertyService(db)
        
        # Get property valuation
        valuation = await property_service.get_property_valuation(
            property_id=property_id,
            method=method
        )
        
        # Log response
        log_response(
            request_id="get_property_valuation",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            property_id=property_id,
            estimated_value=valuation.get("estimated_value")
        )
        
        return valuation
        
    except Exception as e:
        logger.error(f"Failed to get valuation for property {property_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate property valuation"
        )

@router.get("/market/{market_id}/analytics", response_model=dict)
async def get_market_analytics(
    market_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Get comprehensive market analysis for a specific market.
    
    Returns market metrics, trends, forecasts, and risk factors
    for informed investment decisions.
    """
    try:
        # Log request
        log_request(
            request_id="get_market_analytics",
            method="GET",
            path=f"/api/v1/properties/market/{market_id}/analytics",
            market_id=market_id
        )
        
        # Create property service
        property_service = PropertyService(db)
        
        # Get market analytics
        analytics = await property_service.get_market_analytics(market_id)
        
        # Log response
        log_response(
            request_id="get_market_analytics",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            market_id=market_id
        )
        
        return analytics
        
    except Exception as e:
        logger.error(f"Failed to get market analytics for {market_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve market analytics"
        )
