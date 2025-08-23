"""
YieldScout AI - Comparables API Endpoints
Property comparison and AVM functionality
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_

from app.core.database import get_db
from app.models.comparable import Comparable, ComparableType
from app.models.property import Property
from app.schemas.comparable import (
    ComparableCreate,
    ComparableResponse,
    ComparableListResponse,
    ComparableSearchRequest
)
from app.services.comparable import ComparableService

router = APIRouter()

@router.get("/{property_id}/comps", response_model=ComparableListResponse)
async def get_property_comps(
    property_id: str,
    comp_type: Optional[ComparableType] = Query(None, description="Type of comparables to return"),
    limit: int = Query(10, ge=1, le=50, description="Maximum number of comparables to return"),
    db: Session = Depends(get_db)
):
    """
    Get comparables for a specific property.
    
    Returns comparable properties used for AVM and market analysis.
    """
    try:
        service = ComparableService(db)
        comps = await service.get_property_comps(
            property_id=property_id,
            comp_type=comp_type,
            limit=limit
        )
        
        return ComparableListResponse(
            comparables=comps,
            total=len(comps),
            property_id=property_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{property_id}/comps", response_model=ComparableListResponse)
async def find_comps(
    property_id: str,
    request: ComparableSearchRequest,
    db: Session = Depends(get_db)
):
    """
    Find and analyze comparables for a property.
    
    Performs comprehensive comparable analysis with adjustments
    and confidence scoring.
    """
    try:
        service = ComparableService(db)
        comps = await service.find_and_analyze_comps(
            property_id=property_id,
            search_request=request
        )
        
        return ComparableListResponse(
            comparables=comps,
            total=len(comps),
            property_id=property_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/comps/{comp_id}", response_model=ComparableResponse)
async def get_comp(
    comp_id: str,
    db: Session = Depends(get_db)
):
    """
    Get a specific comparable by ID.
    """
    try:
        service = ComparableService(db)
        comp = await service.get_comp(comp_id=comp_id)
        
        if not comp:
            raise HTTPException(status_code=404, detail="Comparable not found")
        
        return comp
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/comps", response_model=ComparableResponse)
async def create_comp(
    comp_data: ComparableCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new comparable property.
    """
    try:
        service = ComparableService(db)
        comp = await service.create_comp(comp_data=comp_data)
        return comp
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/comps/{comp_id}", response_model=ComparableResponse)
async def update_comp(
    comp_id: str,
    comp_data: ComparableCreate,
    db: Session = Depends(get_db)
):
    """
    Update an existing comparable.
    """
    try:
        service = ComparableService(db)
        comp = await service.update_comp(comp_id=comp_id, comp_data=comp_data)
        
        if not comp:
            raise HTTPException(status_code=404, detail="Comparable not found")
        
        return comp
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/comps/{comp_id}")
async def delete_comp(
    comp_id: str,
    db: Session = Depends(get_db)
):
    """
    Delete a comparable.
    """
    try:
        service = ComparableService(db)
        success = await service.delete_comp(comp_id=comp_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Comparable not found")
        
        return {"message": "Comparable deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/comps/{comp_id}/adjustments")
async def calculate_adjustments(
    comp_id: str,
    db: Session = Depends(get_db)
):
    """
    Calculate adjustments for a comparable against its subject property.
    """
    try:
        service = ComparableService(db)
        adjustments = await service.calculate_adjustments(comp_id=comp_id)
        
        if not adjustments:
            raise HTTPException(status_code=404, detail="Comparable not found")
        
        return adjustments
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/comps/market/{market_id}")
async def get_market_comps(
    market_id: str,
    property_type: Optional[str] = Query(None, description="Property type filter"),
    limit: int = Query(20, ge=1, le=100, description="Maximum number of comparables"),
    db: Session = Depends(get_db)
):
    """
    Get market comparables for a specific market area.
    """
    try:
        service = ComparableService(db)
        comps = await service.get_market_comps(
            market_id=market_id,
            property_type=property_type,
            limit=limit
        )
        
        return {
            "comparables": comps,
            "total": len(comps),
            "market_id": market_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
