"""
YieldScout AI - Underwriting API Routes
Property underwriting analysis and financial modeling endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
import structlog

from app.core.database import get_db
from app.core.logging import log_request, log_response
from app.schemas.underwriting import UnderwritingResponse, UnderwritingCreate, UnderwritingScenario
from app.services.underwriting import UnderwritingService

# Setup logging
logger = structlog.get_logger()

# Create router
router = APIRouter()

@router.post("/analyze", response_model=UnderwritingResponse)
async def analyze_property(
    underwriting_data: UnderwritingCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Perform comprehensive property underwriting analysis.
    
    This endpoint analyzes a property's investment potential using AI-powered
    financial modeling, market analysis, and risk assessment.
    """
    try:
        # Log request
        log_request(
            request_id="analyze_property",
            method="POST",
            path="/api/v1/underwriting/analyze",
            property_id=underwriting_data.property_id
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Perform underwriting analysis
        analysis = await underwriting_service.analyze_property(underwriting_data)
        
        # Log response
        log_response(
            request_id="analyze_property",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            property_id=underwriting_data.property_id,
            cap_rate=analysis.cap_rate,
            dscr=analysis.dscr
        )
        
        return analysis
        
    except Exception as e:
        logger.error(f"Underwriting analysis failed: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to perform underwriting analysis"
        )

@router.get("/{underwriting_id}", response_model=UnderwritingResponse)
async def get_underwriting_analysis(
    underwriting_id: str,
    db: AsyncSession = Depends(get_db)
):
    """
    Retrieve a specific underwriting analysis by ID.
    
    Returns the complete underwriting analysis including financial metrics,
    cash flow projections, and risk assessment.
    """
    try:
        # Log request
        log_request(
            request_id="get_underwriting_analysis",
            method="GET",
            path=f"/api/v1/underwriting/{underwriting_id}",
            underwriting_id=underwriting_id
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Get underwriting analysis
        analysis = await underwriting_service.get_underwriting_by_id(underwriting_id)
        
        if not analysis:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Underwriting analysis not found"
            )
        
        # Log response
        log_response(
            request_id="get_underwriting_analysis",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            underwriting_id=underwriting_id
        )
        
        return analysis
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get underwriting {underwriting_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve underwriting analysis"
        )

@router.post("/{underwriting_id}/scenarios", response_model=dict)
async def run_scenario_analysis(
    underwriting_id: str,
    scenarios: List[UnderwritingScenario],
    db: AsyncSession = Depends(get_db)
):
    """
    Run scenario analysis on an existing underwriting.
    
    This endpoint allows users to test different assumptions and market
    conditions to understand the impact on investment returns.
    """
    try:
        # Log request
        log_request(
            request_id="run_scenario_analysis",
            method="POST",
            path=f"/api/v1/underwriting/{underwriting_id}/scenarios",
            underwriting_id=underwriting_id,
            scenarios_count=len(scenarios)
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Run scenario analysis
        results = await underwriting_service.run_scenario_analysis(
            underwriting_id=underwriting_id,
            scenarios=scenarios
        )
        
        # Log response
        log_response(
            request_id="run_scenario_analysis",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            underwriting_id=underwriting_id,
            scenarios_analyzed=len(results.get("scenarios", []))
        )
        
        return results
        
    except Exception as e:
        logger.error(f"Scenario analysis failed for {underwriting_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to run scenario analysis"
        )

@router.get("/{underwriting_id}/sensitivity", response_model=dict)
async def get_sensitivity_analysis(
    underwriting_id: str,
    variables: Optional[List[str]] = Query(None, description="Variables to analyze"),
    ranges: Optional[dict] = Query(None, description="Variable ranges"),
    db: AsyncSession = Depends(get_db)
):
    """
    Perform sensitivity analysis on key variables.
    
    Analyzes how changes in key variables (rent, expenses, interest rates, etc.)
    affect the investment's financial performance.
    """
    try:
        # Log request
        log_request(
            request_id="get_sensitivity_analysis",
            method="GET",
            path=f"/api/v1/underwriting/{underwriting_id}/sensitivity",
            underwriting_id=underwriting_id,
            variables=variables
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Get sensitivity analysis
        sensitivity = await underwriting_service.get_sensitivity_analysis(
            underwriting_id=underwriting_id,
            variables=variables,
            ranges=ranges
        )
        
        # Log response
        log_response(
            request_id="get_sensitivity_analysis",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            underwriting_id=underwriting_id
        )
        
        return sensitivity
        
    except Exception as e:
        logger.error(f"Sensitivity analysis failed for {underwriting_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to perform sensitivity analysis"
        )

@router.get("/{underwriting_id}/cashflow", response_model=dict)
async def get_cash_flow_projection(
    underwriting_id: str,
    years: int = Query(10, ge=1, le=30, description="Projection years"),
    include_tax_analysis: bool = Query(True, description="Include tax analysis"),
    db: AsyncSession = Depends(get_db)
):
    """
    Generate detailed cash flow projections.
    
    Returns year-by-year cash flow projections including income, expenses,
    debt service, and tax implications.
    """
    try:
        # Log request
        log_request(
            request_id="get_cash_flow_projection",
            method="GET",
            path=f"/api/v1/underwriting/{underwriting_id}/cashflow",
            underwriting_id=underwriting_id,
            years=years
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Get cash flow projection
        cashflow = await underwriting_service.get_cash_flow_projection(
            underwriting_id=underwriting_id,
            years=years,
            include_tax_analysis=include_tax_analysis
        )
        
        # Log response
        log_response(
            request_id="get_cash_flow_projection",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            underwriting_id=underwriting_id,
            projection_years=years
        )
        
        return cashflow
        
    except Exception as e:
        logger.error(f"Cash flow projection failed for {underwriting_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate cash flow projection"
        )

@router.post("/{underwriting_id}/export", response_model=dict)
async def export_underwriting_report(
    underwriting_id: str,
    format: str = Query("pdf", description="Export format (pdf, excel, json)"),
    include_charts: bool = Query(True, description="Include charts and graphs"),
    db: AsyncSession = Depends(get_db)
):
    """
    Export underwriting analysis as a comprehensive report.
    
    Generates a professional report with all analysis results, charts,
    and supporting documentation.
    """
    try:
        # Log request
        log_request(
            request_id="export_underwriting_report",
            method="POST",
            path=f"/api/v1/underwriting/{underwriting_id}/export",
            underwriting_id=underwriting_id,
            format=format
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Export report
        export_result = await underwriting_service.export_report(
            underwriting_id=underwriting_id,
            format=format,
            include_charts=include_charts
        )
        
        # Log response
        log_response(
            request_id="export_underwriting_report",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            underwriting_id=underwriting_id,
            format=format
        )
        
        return export_result
        
    except Exception as e:
        logger.error(f"Report export failed for {underwriting_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to export underwriting report"
        )

@router.get("/property/{property_id}/history", response_model=dict)
async def get_property_underwriting_history(
    property_id: str,
    limit: int = Query(10, ge=1, le=50, description="Number of analyses to return"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get underwriting analysis history for a property.
    
    Returns a list of all underwriting analyses performed on a specific
    property, including dates and key metrics.
    """
    try:
        # Log request
        log_request(
            request_id="get_property_underwriting_history",
            method="GET",
            path=f"/api/v1/underwriting/property/{property_id}/history",
            property_id=property_id,
            limit=limit
        )
        
        # Create underwriting service
        underwriting_service = UnderwritingService(db)
        
        # Get underwriting history
        history = await underwriting_service.get_property_underwriting_history(
            property_id=property_id,
            limit=limit
        )
        
        # Log response
        log_response(
            request_id="get_property_underwriting_history",
            status_code=200,
            duration_ms=0,  # TODO: Add actual timing
            property_id=property_id,
            analyses_count=len(history.get("analyses", []))
        )
        
        return history
        
    except Exception as e:
        logger.error(f"Failed to get underwriting history for {property_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve underwriting history"
        )
