#!/usr/bin/env python3
"""
Mock server for YieldScout AI API development and testing
"""

import json
import time
from typing import Dict, List, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# Mock data
MOCK_PROPERTIES = [
    {
        "id": "prop_001",
        "address": "123 Main St, Austin, TX 78701",
        "property_type": "residential",
        "listing_price": 450000,
        "sqft": 2200,
        "beds": 3,
        "baths": 2,
        "year_built": 2015,
        "lot_size": 5000,
        "coordinates": {"lat": 30.2672, "lng": -97.7431},
        "images": ["https://example.com/prop1.jpg"],
        "status": "active",
        "description": "Beautiful 3-bedroom home in downtown Austin",
        "features": ["Hardwood floors", "Granite countertops", "Backyard"],
        "zoning": "SF-3",
        "source": "mls",
        "organization_id": "org_001",
        "created_at": "2024-01-15T10:00:00Z",
        "updated_at": "2024-01-15T10:00:00Z"
    },
    {
        "id": "prop_002",
        "address": "456 Oak Ave, Dallas, TX 75201",
        "property_type": "commercial",
        "listing_price": 1200000,
        "sqft": 5000,
        "beds": 0,
        "baths": 2,
        "year_built": 2010,
        "lot_size": 8000,
        "coordinates": {"lat": 32.7767, "lng": -96.7970},
        "images": ["https://example.com/prop2.jpg"],
        "status": "active",
        "description": "Prime commercial space in downtown Dallas",
        "features": ["High ceilings", "Loading dock", "Parking"],
        "zoning": "C-2",
        "source": "broker",
        "organization_id": "org_001",
        "created_at": "2024-01-16T14:30:00Z",
        "updated_at": "2024-01-16T14:30:00Z"
    }
]

MOCK_UNDERWRITING = [
    {
        "id": "uw_001",
        "property_id": "prop_001",
        "user_id": "user_001",
        "status": "completed",
        "inputs": {
            "purchase_price": 450000,
            "down_payment_percent": 20,
            "interest_rate": 6.5,
            "loan_term_years": 30,
            "property_tax_rate": 2.5,
            "insurance_rate": 0.5,
            "property_management_rate": 8,
            "vacancy_rate": 5,
            "maintenance_rate": 3,
            "hoa_fees": 0,
            "utilities": 150,
            "monthly_rent": 2800,
            "appreciation_rate": 3,
            "exit_cap_rate": 5.5,
            "holding_period_years": 5
        },
        "outputs": {
            "loan_amount": 360000,
            "monthly_payment": 2275,
            "dscr": 1.23,
            "cash_on_cash": 8.5,
            "irr": 12.3,
            "cap_rate": 6.2,
            "break_even_ratio": 0.81,
            "payback_period": 11.8
        },
        "scenarios": [],
        "sensitivity_analysis": {},
        "created_at": "2024-01-15T11:00:00Z",
        "updated_at": "2024-01-15T11:00:00Z"
    }
]

# Create FastAPI app
app = FastAPI(
    title="YieldScout AI Mock API",
    description="Mock API for development and testing",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "yieldscout-ai-mock-api",
        "version": "1.0.0",
        "timestamp": time.time()
    }

# Properties endpoints
@app.get("/api/v1/properties")
async def get_properties():
    """Get all properties"""
    return {
        "data": MOCK_PROPERTIES,
        "pagination": {
            "page": 1,
            "limit": 10,
            "total": len(MOCK_PROPERTIES),
            "pages": 1
        }
    }

@app.get("/api/v1/properties/{property_id}")
async def get_property(property_id: str):
    """Get property by ID"""
    for prop in MOCK_PROPERTIES:
        if prop["id"] == property_id:
            return {"data": prop}
    raise HTTPException(status_code=404, detail="Property not found")

@app.post("/api/v1/properties")
async def create_property(property_data: Dict[str, Any]):
    """Create new property"""
    new_property = {
        "id": f"prop_{len(MOCK_PROPERTIES) + 1:03d}",
        **property_data,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ")
    }
    MOCK_PROPERTIES.append(new_property)
    return {"data": new_property}

# Underwriting endpoints
@app.get("/api/v1/underwriting")
async def get_underwriting():
    """Get all underwriting analyses"""
    return {
        "data": MOCK_UNDERWRITING,
        "pagination": {
            "page": 1,
            "limit": 10,
            "total": len(MOCK_UNDERWRITING),
            "pages": 1
        }
    }

@app.get("/api/v1/underwriting/{uw_id}")
async def get_underwriting_by_id(uw_id: str):
    """Get underwriting analysis by ID"""
    for uw in MOCK_UNDERWRITING:
        if uw["id"] == uw_id:
            return {"data": uw}
    raise HTTPException(status_code=404, detail="Underwriting analysis not found")

@app.post("/api/v1/underwriting")
async def create_underwriting(uw_data: Dict[str, Any]):
    """Create new underwriting analysis"""
    new_uw = {
        "id": f"uw_{len(MOCK_UNDERWRITING) + 1:03d}",
        **uw_data,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ")
    }
    MOCK_UNDERWRITING.append(new_uw)
    return {"data": new_uw}

# Analytics endpoints
@app.get("/api/v1/analytics/market/{market_id}")
async def get_market_analytics(market_id: str):
    """Get market analytics"""
    return {
        "data": {
            "market_id": market_id,
            "market_name": "Austin, TX",
            "analysis_date": time.strftime("%Y-%m-%d"),
            "metrics": {
                "median_price": 450000,
                "price_trend": "increasing",
                "inventory": 1250,
                "days_on_market": 45,
                "cap_rate_range": {
                    "min": 4.5,
                    "max": 7.2,
                    "avg": 5.8
                },
                "rent_growth": "3.2%"
            },
            "forecasts": {
                "price_growth_1y": "5.2%",
                "price_growth_3y": "12.8%",
                "rent_growth_1y": "4.1%"
            },
            "risk_factors": [
                {
                    "factor": "Interest rate volatility",
                    "impact": "medium",
                    "description": "Rising interest rates may impact affordability"
                }
            ]
        }
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
