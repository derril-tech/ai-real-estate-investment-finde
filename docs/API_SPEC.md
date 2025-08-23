# API Specification - YieldScout AI

This document outlines the comprehensive API specification for the YieldScout AI platform, including endpoints, request/response schemas, authentication, and error handling.

## 🔐 Authentication

### JWT Token Authentication
- **Access Token**: Short-lived token for API requests (15 minutes)
- **Refresh Token**: Long-lived token for obtaining new access tokens (7 days)
- **Header Format**: `Authorization: Bearer <token>`

### Authentication Endpoints

#### POST /api/v1/auth/login
Login with email and password.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 900,
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "analyst",
    "subscription_plan": "professional",
    "api_calls_remaining": 4850
  }
}
```

#### POST /api/v1/auth/refresh
Refresh access token using refresh token.

**Request:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### POST /api/v1/auth/logout
Invalidate current tokens.

## 🏠 Properties API

### GET /api/v1/properties/search
Search for properties with advanced filtering and geospatial queries.

**Query Parameters:**
- `location` (string): Address, city, or coordinates
- `property_type` (enum): single_family, multi_family, condo, commercial, etc.
- `price_min` (number): Minimum price
- `price_max` (number): Maximum price
- `sqft_min` (number): Minimum square footage
- `sqft_max` (number): Maximum square footage
- `beds_min` (number): Minimum bedrooms
- `beds_max` (number): Maximum bedrooms
- `baths_min` (number): Minimum bathrooms
- `baths_max` (number): Maximum bathrooms
- `cap_rate_min` (number): Minimum cap rate percentage
- `cap_rate_max` (number): Maximum cap rate percentage
- `dscr_min` (number): Minimum DSCR
- `radius` (number): Search radius in miles
- `page` (number): Page number (default: 1)
- `limit` (number): Results per page (default: 20, max: 100)

**Response:**
```json
{
  "properties": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "address": "123 Main St, Austin, TX 78701",
      "street_address": "123 Main St",
      "city": "Austin",
      "state": "TX",
      "zip_code": "78701",
      "latitude": 30.2672,
      "longitude": -97.7431,
      "property_type": "single_family",
      "status": "active",
      "list_price": 250000.00,
      "rent_estimate": 1800.00,
      "cap_rate": 8.5,
      "investment_score": 85.2,
      "risk_score": 23.1,
      "bedrooms": 3,
      "bathrooms": 2.0,
      "square_feet": 1200,
      "lot_size": 7200.0,
      "year_built": 2010,
      "primary_image_url": "https://storage.example.com/images/...",
      "is_featured": false,
      "is_hot": true,
      "is_new_listing": false,
      "full_address": "123 Main St, Austin, TX 78701",
      "is_sold": false,
      "is_for_sale": true,
      "price_per_sqft_calculated": 208.33,
      "rent_per_sqft_calculated": 1.50,
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T12:30:45Z"
    }
  ],
  "total_count": 247,
  "page": 1,
  "limit": 20,
  "total_pages": 13,
  "has_next": true,
  "has_prev": false,
  "search_filters": {
    "location": "Austin, TX",
    "property_type": "single_family",
    "price_min": 200000,
    "price_max": 400000
  },
  "search_duration_ms": 45.2
}
```

### GET /api/v1/properties/{property_id}
Get detailed property information by ID.

**Response:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "address": "123 Main St, Austin, TX 78701",
  "property_type": "single_family",
  "status": "active",
  "list_price": 250000.00,
  "rent_estimate": 1800.00,
  "features": {
    "garage": true,
    "pool": false,
    "fireplace": true,
    "updated_kitchen": true
  },
  "amenities": ["garage", "fireplace", "updated_kitchen"],
  "market_data": {
    "median_price": 275000,
    "price_per_sqft": 210,
    "days_on_market_avg": 25
  },
  "ai_analysis": {
    "investment_summary": "Strong cash flow potential...",
    "risk_factors": ["Interest rate sensitivity", "Market concentration"],
    "opportunities": ["Below market rent", "Value-add potential"]
  },
  "tax_assessment": 235000.00,
  "annual_taxes": 2400.00,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T12:30:45Z"
}
```

### POST /api/v1/properties
Create a new property listing.

**Request:**
```json
{
  "address": "456 Oak Ave, Dallas, TX 75201",
  "street_address": "456 Oak Ave",
  "city": "Dallas",
  "state": "TX",
  "zip_code": "75201",
  "property_type": "multi_family",
  "list_price": 480000.00,
  "bedrooms": 8,
  "bathrooms": 6.0,
  "square_feet": 2400,
  "year_built": 2005,
  "notes": "Duplex with separate entrances"
}
```

### GET /api/v1/properties/{property_id}/comps
Generate comparable properties analysis.

**Query Parameters:**
- `radius_miles` (number): Search radius (default: 1.0)
- `max_comps` (number): Maximum comparables (default: 10, max: 50)
- `property_types` (array): Property types to include
- `sold_within_months` (number): Sold within months (default: 12)
- `similar_sqft` (boolean): Require similar square footage

**Response:**
```json
{
  "subject_property": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "address": "123 Main St, Austin, TX 78701",
    "list_price": 250000.00
  },
  "comps": [
    {
      "id": "comp-uuid-1",
      "address": "125 Main St, Austin, TX 78701",
      "sold_price": 245000.00,
      "sold_date": "2023-10-15T00:00:00Z",
      "distance_miles": 0.1,
      "similarity_score": 95.2,
      "adjustments": {
        "size_adjustment": 5000,
        "condition_adjustment": -2000,
        "location_adjustment": 0
      },
      "adjusted_price": 248000.00
    }
  ],
  "analysis": {
    "estimated_value": 247500.00,
    "confidence_band": {
      "low": 235000.00,
      "high": 260000.00
    },
    "confidence_score": 87.5,
    "methodology": "Adjusted sales comparison approach"
  },
  "metadata": {
    "search_radius_miles": 1.0,
    "comps_found": 8,
    "comps_used": 5
  }
}
```

### GET /api/v1/properties/{property_id}/valuation
Get AI-powered property valuation using hybrid AVM.

**Query Parameters:**
- `method` (string): Valuation method (default: "hybrid")

**Response:**
```json
{
  "property_id": "550e8400-e29b-41d4-a716-446655440000",
  "estimated_value": 247500.00,
  "confidence_interval": {
    "low": 235000.00,
    "high": 260000.00
  },
  "confidence_score": 87.5,
  "method": "hybrid",
  "factors": [
    {
      "factor": "comparable_sales",
      "weight": 0.4,
      "value": 245000.00
    },
    {
      "factor": "market_trends",
      "weight": 0.3,
      "value": 252000.00
    },
    {
      "factor": "property_features",
      "weight": 0.3,
      "value": 246000.00
    }
  ],
  "last_updated": "2023-12-01T10:30:00Z"
}
```

### GET /api/v1/properties/market/{market_id}/analytics
Get comprehensive market analysis.

**Response:**
```json
{
  "market_id": "austin-tx-78701",
  "market_name": "Austin, TX 78701",
  "metrics": {
    "median_price": 275000.00,
    "median_price_per_sqft": 210.50,
    "median_rent": 1950.00,
    "median_cap_rate": 7.8,
    "inventory_count": 1250,
    "days_on_market_avg": 28,
    "price_growth_yoy": 8.3,
    "rent_growth_yoy": 12.4
  },
  "trends": {
    "price_trend": "increasing",
    "inventory_trend": "decreasing",
    "demand_trend": "high"
  },
  "forecasts": {
    "price_forecast_12m": 5.5,
    "rent_forecast_12m": 8.2
  },
  "risk_factors": [
    {
      "factor": "interest_rate_sensitivity",
      "level": "medium",
      "description": "Market sensitive to interest rate changes"
    }
  ]
}
```

## 🔍 Comparables API

### GET /api/v1/comps/{property_id}/comps
Get comparable properties for AVM analysis.

**Query Parameters:**
- `comp_type` (enum, optional): Type of comparables (sale, rental, listing, off_market)
- `limit` (integer, optional): Maximum number of comparables (default: 10, max: 50)

**Response:**
```json
{
  "comparables": [
    {
      "id": "comp-uuid-1",
      "subject_property_id": "550e8400-e29b-41d4-a716-446655440000",
      "comp_address": "125 Main St, Austin, TX 78701",
      "comp_type": "sale",
      "sale_price": 245000.00,
      "sale_date": "2023-10-15T00:00:00Z",
      "square_feet": 1850,
      "bedrooms": 3,
      "bathrooms": 2.0,
      "distance_meters": 150.0,
      "similarity_score": 95.2,
      "adjustments": {
        "size": 5000,
        "bedrooms": 0,
        "bathrooms": 0,
        "year_built": -2000
      },
      "adjusted_price": 248000.00,
      "confidence_score": 87.5,
      "evidence": {
        "data_source": "MLS",
        "verification_status": "verified",
        "last_updated": "2023-12-01T10:30:00Z"
      }
    }
  ],
  "total": 8,
  "property_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### POST /api/v1/comps/{property_id}/comps
Find and analyze comparables for a property.

**Request:**
```json
{
  "search_radius_miles": 1.0,
  "max_comparables": 10,
  "property_types": ["single_family", "condo"],
  "sold_within_months": 12,
  "similar_sqft_tolerance": 0.2,
  "min_similarity_score": 70.0,
  "include_adjustments": true
}
```

**Response:**
```json
{
  "comparables": [
    {
      "id": "comp-uuid-1",
      "comp_address": "125 Main St, Austin, TX 78701",
      "sale_price": 245000.00,
      "adjusted_price": 248000.00,
      "similarity_score": 95.2,
      "confidence_score": 87.5,
      "adjustments": {
        "total_adjustment": 3000,
        "adjustment_details": {
          "size_adjustment": 5000,
          "condition_adjustment": -2000
        }
      }
    }
  ],
  "analysis_summary": {
    "estimated_value": 247500.00,
    "confidence_band": {
      "low": 235000.00,
      "high": 260000.00
    },
    "methodology": "Sales comparison approach with AI adjustments"
  }
}
```

### POST /api/v1/comps/{comp_id}/adjustments
Calculate adjustments for a comparable against its subject property.

**Response:**
```json
{
  "comparable_id": "comp-uuid-1",
  "subject_property_id": "550e8400-e29b-41d4-a716-446655440000",
  "adjustments": {
    "size": {
      "subject_sqft": 2000,
      "comp_sqft": 1850,
      "difference": 150,
      "adjustment_amount": 5000,
      "adjustment_per_sqft": 33.33
    },
    "bedrooms": {
      "subject_beds": 3,
      "comp_beds": 3,
      "difference": 0,
      "adjustment_amount": 0
    },
    "bathrooms": {
      "subject_baths": 2.5,
      "comp_baths": 2.0,
      "difference": 0.5,
      "adjustment_amount": 2500
    },
    "year_built": {
      "subject_year": 2010,
      "comp_year": 2005,
      "difference": 5,
      "adjustment_amount": -2000
    }
  },
  "total_adjustment": 5500,
  "adjusted_price": 250500.00,
  "original_price": 245000.00
}
```

## 💰 Underwriting API

### POST /api/v1/underwriting/analyze
Perform comprehensive property underwriting analysis.

**Request:**
```json
{
  "property_id": "550e8400-e29b-41d4-a716-446655440000",
  "purchase_price": 250000.00,
  "down_payment_percent": 25.0,
  "interest_rate": 7.5,
  "loan_term_years": 30,
  "loan_type": "conventional",
  "gross_monthly_rent": 1800.00,
  "other_income": 0.00,
  "vacancy_rate": 5.0,
  "management_fee_percent": 8.0,
  "property_taxes": 2400.00,
  "insurance": 800.00,
  "maintenance_percent": 5.0,
  "repairs_percent": 3.0,
  "appreciation_rate": 3.0,
  "rent_growth_rate": 3.0,
  "expense_growth_rate": 2.5,
  "holding_period_years": 10,
  "selling_costs_percent": 6.0,
  "capital_gains_tax_rate": 15.0,
  "analysis_name": "Base Case Analysis",
  "include_tax_analysis": true,
  "include_amortization": true,
  "include_appreciation": true
}
```

**Response:**
```json
{
  "id": "underwriting-uuid-123",
  "property_id": "550e8400-e29b-41d4-a716-446655440000",
  "analysis_name": "Base Case Analysis",
  "status": "completed",
  "purchase_price": 250000.00,
  "down_payment_percent": 25.0,
  "loan_amount": 187500.00,
  "interest_rate": 7.5,
  "loan_term_years": 30,
  "gross_monthly_rent": 1800.00,
  "results": {
    "cap_rate": 8.52,
    "cash_on_cash_return": 12.34,
    "total_return": 14.75,
    "internal_rate_of_return": 14.75,
    "net_present_value": 45230.00,
    "dscr": 1.42,
    "breakeven_occupancy": 78.5,
    "gross_rent_multiplier": 11.57,
    "price_per_sqft": 208.33,
    "rent_per_sqft": 1.50,
    "payback_period_years": 8.1,
    "equity_build_up": 125000.00,
    "total_profit": 180000.00,
    "risk_score": 25.3,
    "investment_grade": "A",
    "monthly_cash_flows": [
      {
        "year": 1,
        "month": 1,
        "gross_rent": 1800.00,
        "total_expenses": 450.00,
        "debt_service": 1311.64,
        "cash_flow_before_tax": 38.36,
        "accumulated_cash_flow": 38.36
      }
    ],
    "annual_cash_flows": [
      {
        "year": 1,
        "gross_rent": 21600.00,
        "total_expenses": 5400.00,
        "net_operating_income": 16200.00,
        "debt_service": 15739.68,
        "cash_flow_before_tax": 460.32,
        "cash_flow_after_tax": 392.27,
        "accumulated_cash_flow": 460.32,
        "remaining_loan_balance": 185234.56
      }
    ]
  },
  "created_at": "2023-12-01T10:00:00Z",
  "updated_at": "2023-12-01T10:02:15Z",
  "created_by": "user-uuid-456"
}
```

### GET /api/v1/underwriting/{underwriting_id}
Get underwriting analysis by ID.

### POST /api/v1/underwriting/{underwriting_id}/scenarios
Run scenario analysis on existing underwriting.

**Request:**
```json
{
  "scenarios": [
    {
      "scenario_name": "Conservative Case",
      "scenario_description": "Higher vacancy, lower rent growth",
      "vacancy_rate": 8.0,
      "rent_growth_rate": 1.5,
      "expense_growth_rate": 3.0
    },
    {
      "scenario_name": "Optimistic Case",
      "scenario_description": "Lower vacancy, higher rent growth",
      "vacancy_rate": 3.0,
      "rent_growth_rate": 5.0,
      "expense_growth_rate": 2.0
    }
  ]
}
```

### GET /api/v1/underwriting/{underwriting_id}/sensitivity
Perform sensitivity analysis on key variables.

### GET /api/v1/underwriting/{underwriting_id}/cashflow
Generate detailed cash flow projections.

**Query Parameters:**
- `years` (number): Projection years (default: 10, max: 30)
- `include_tax_analysis` (boolean): Include tax analysis

### POST /api/v1/underwriting/{underwriting_id}/export
Export underwriting report.

**Request:**
```json
{
  "format": "pdf",
  "include_charts": true
}
```

**Response:**
```json
{
  "report_url": "https://storage.example.com/reports/underwriting-123.pdf",
  "format": "pdf",
  "file_size": 2048576,
  "expires_at": "2023-12-08T10:00:00Z"
}
```

### GET /api/v1/underwriting/property/{property_id}/history
Get underwriting analysis history for a property.

## 📄 Documents API

### POST /api/v1/documents/ingest
Ingest and process documents for AI-powered extraction.

**Request:** Multipart form data
- `property_id` (string): Associated property UUID
- `document_type` (enum): t12, rent_roll, om, inspection, appraisal, survey, title, lease, contract, financial, market_report, other
- `file` (file): Document file to upload
- `title` (string, optional): Document title
- `description` (string, optional): Document description

**Response:**
```json
{
  "document": {
    "id": "document-uuid-789",
    "property_id": "550e8400-e29b-41d4-a716-446655440000",
    "document_type": "t12",
    "title": "Q4 2023 T12 Statement",
    "filename": "property_t12.pdf",
    "file_size": 1048576,
    "url": "https://storage.example.com/documents/...",
    "status": "processing",
    "created_at": "2023-12-01T11:00:00Z"
  },
  "processing_status": "started",
  "extracted_data": null,
  "message": "Document uploaded and processing started"
}
```

### GET /api/v1/documents/{property_id}/documents
Get documents for a specific property.

**Query Parameters:**
- `document_type` (enum, optional): Filter by document type
- `status` (enum, optional): Filter by processing status (uploaded, processing, processed, failed, expired)
- `limit` (integer, optional): Maximum number of documents (default: 20, max: 100)

**Response:**
```json
{
  "documents": [
    {
      "id": "document-uuid-789",
      "document_type": "t12",
      "title": "Q4 2023 T12 Statement",
      "filename": "property_t12.pdf",
      "status": "processed",
      "confidence_scores": {
        "overall": 0.87,
        "extraction": 0.85,
        "completeness": 0.89
      },
      "created_at": "2023-12-01T11:00:00Z",
      "processing_completed_at": "2023-12-01T11:05:32Z"
    }
  ],
  "total": 5,
  "property_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### GET /api/v1/documents/documents/{document_id}
Get specific document details.

**Response:**
```json
{
  "id": "document-uuid-789",
  "property_id": "550e8400-e29b-41d4-a716-446655440000",
  "document_type": "t12",
  "title": "Q4 2023 T12 Statement",
  "filename": "property_t12.pdf",
  "file_size": 1048576,
  "url": "https://storage.example.com/documents/...",
  "status": "processed",
  "structured_data": {
    "gross_revenue": 216000.00,
    "operating_expenses": 54000.00,
    "net_operating_income": 162000.00,
    "vacancy_rate": 0.05,
    "expense_ratio": 0.25,
    "period": "2023-Q4"
  },
  "kpis": {
    "noi": 162000.00,
    "expense_ratio": 0.25,
    "vacancy_rate": 0.05,
    "gross_rent_multiplier": 8.5
  },
  "anomalies": [
    {
      "type": "unusual_value",
      "field": "vacancy_rate",
      "severity": "medium",
      "description": "High vacancy rate detected"
    }
  ],
  "citations": [
    {
      "type": "source_document",
      "source": "Uploaded Document",
      "reference": "Document ID: document-uuid-789",
      "confidence": 0.85
    }
  ],
  "confidence_scores": {
    "overall": 0.87,
    "extraction": 0.85,
    "completeness": 0.89
  }
}
```

### GET /api/v1/documents/documents/{document_id}/extracted-data
Get extracted data from a processed document.

**Response:**
```json
{
  "document_id": "document-uuid-789",
  "document_type": "t12",
  "extracted_data": {
    "gross_revenue": 216000.00,
    "operating_expenses": 54000.00,
    "net_operating_income": 162000.00,
    "vacancy_rate": 0.05,
    "expense_ratio": 0.25,
    "period": "2023-Q4",
    "extraction_confidence": 0.85
  },
  "confidence_scores": {
    "overall": 0.87,
    "extraction": 0.85,
    "completeness": 0.89
  }
}
```

### GET /api/v1/documents/documents/{document_id}/kpis
Get KPIs extracted from a document.

**Response:**
```json
{
  "document_id": "document-uuid-789",
  "document_type": "t12",
  "kpis": {
    "noi": 162000.00,
    "expense_ratio": 0.25,
    "vacancy_rate": 0.05,
    "gross_rent_multiplier": 8.5
  },
  "confidence": 0.87
}
```

### GET /api/v1/documents/documents/{document_id}/anomalies
Get anomalies detected in a document.

**Response:**
```json
{
  "document_id": "document-uuid-789",
  "anomalies": [
    {
      "type": "unusual_value",
      "field": "vacancy_rate",
      "severity": "medium",
      "description": "High vacancy rate detected"
    },
    {
      "type": "missing_data",
      "field": "net_operating_income",
      "severity": "high",
      "description": "Missing NOI data"
    }
  ],
  "total_anomalies": 2
}
```

## 📝 Memos API

### POST /api/v1/memos/{property_id}
Generate an Investment Committee memo for a property.

**Request:**
```json
{
  "title": "Investment Analysis - 123 Main St",
  "template_name": "standard_ic_memo",
  "include_sections": [
    "executive_summary",
    "property_overview", 
    "market_analysis",
    "financial_analysis",
    "comparable_analysis",
    "risk_assessment",
    "recommendation"
  ],
  "custom_instructions": "Focus on cash flow stability and market growth potential",
  "underwriting_id": "underwriting-uuid-123",
  "auto_generate": true
}
```

**Response:**
```json
{
  "id": "memo-uuid-456",
  "property_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Investment Analysis - 123 Main St",
  "version": 1,
  "status": "draft",
  "sections_json": {
    "executive_summary": {
      "content": "This investment opportunity presents a compelling case for acquisition...",
      "updated_at": "2023-12-01T12:00:00Z"
    },
    "financial_analysis": {
      "content": "The property demonstrates strong financial metrics with a cap rate of 8.5%...",
      "updated_at": "2023-12-01T12:00:00Z"
    },
    "recommendation": {
      "content": "RECOMMEND APPROVAL - This property meets all investment criteria...",
      "updated_at": "2023-12-01T12:00:00Z"
    }
  },
  "key_metrics": {
    "cap_rate": 8.5,
    "cash_on_cash": 12.3,
    "dscr": 1.45,
    "investment_score": 87.2
  },
  "citations_json": [
    {
      "type": "comparable",
      "source": "MLS",
      "reference": "125 Main St Sale",
      "value": 245000.00,
      "date": "2023-10-15"
    },
    {
      "type": "underwriting",
      "source": "AI Analysis",
      "reference": "underwriting-uuid-123",
      "confidence": 0.87
    }
  ],
  "pdf_url": null,
  "ai_generated": true,
  "created_at": "2023-12-01T12:00:00Z"
}
```

### GET /api/v1/memos/{property_id}/memos
Get memos for a specific property.

**Query Parameters:**
- `status` (enum, optional): Filter by memo status (draft, in_review, approved, rejected, published)
- `limit` (integer, optional): Maximum number of memos (default: 10, max: 50)

**Response:**
```json
{
  "memos": [
    {
      "id": "memo-uuid-456",
      "title": "Investment Analysis - 123 Main St",
      "status": "approved",
      "version": 2,
      "recommendation": "approve",
      "key_metrics": {
        "cap_rate": 8.5,
        "investment_score": 87.2
      },
      "created_at": "2023-12-01T12:00:00Z",
      "approved_at": "2023-12-02T14:30:00Z"
    }
  ],
  "total": 3,
  "property_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### GET /api/v1/memos/memos/{memo_id}
Get a specific memo by ID.

**Response:**
```json
{
  "id": "memo-uuid-456",
  "property_id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Investment Analysis - 123 Main St",
  "version": 2,
  "status": "approved",
  "sections_json": {
    "executive_summary": {
      "content": "This investment opportunity presents...",
      "updated_at": "2023-12-01T12:00:00Z"
    },
    "recommendation": {
      "content": "RECOMMEND APPROVAL...",
      "updated_at": "2023-12-01T12:00:00Z"
    }
  },
  "executive_summary": "This investment opportunity presents a compelling case...",
  "investment_thesis": "The property offers strong fundamentals...",
  "recommendation": "approve",
  "citations_json": [
    {
      "type": "comparable",
      "source": "MLS",
      "reference": "125 Main St Sale",
      "confidence": 0.85
    }
  ],
  "pdf_url": "https://storage.example.com/memos/memo-456.pdf",
  "is_approved": true,
  "is_published": false,
  "has_pdf": true,
  "created_at": "2023-12-01T12:00:00Z",
  "approved_at": "2023-12-02T14:30:00Z"
}
```

### POST /api/v1/memos/memos/{memo_id}/export
Export memo to various formats.

**Query Parameters:**
- `format` (string): Export format (pdf, docx, html) - default: pdf

**Response:**
```json
{
  "memo_id": "memo-uuid-456",
  "format": "pdf",
  "export_url": "https://storage.example.com/exports/memo-456.pdf",
  "file_size": 2048576,
  "expires_at": "2023-12-08T12:00:00Z",
  "status": "completed"
}
```

### GET /api/v1/memos/memos/{memo_id}/sections/{section}
Get a specific section of a memo.

**Response:**
```json
{
  "memo_id": "memo-uuid-456",
  "section": "executive_summary",
  "content": "This investment opportunity presents a compelling case for acquisition...",
  "updated_at": "2023-12-01T12:00:00Z",
  "citations": [
    {
      "type": "underwriting",
      "reference": "Cap rate: 8.5%",
      "source": "underwriting-uuid-123"
    }
  ]
}
```

### POST /api/v1/memos/memos/{memo_id}/review
Review and approve/reject a memo.

**Request:**
```json
{
  "approved": true,
  "review_notes": "Excellent analysis. Recommend proceeding with acquisition."
}
```

**Response:**
```json
{
  "message": "Memo approved successfully",
  "status": "approved",
  "reviewed_at": "2023-12-02T14:30:00Z"
}
```

## 🔔 Alerts API

### POST /api/v1/alerts
Create property alert with search criteria.

**Request:**
```json
{
  "name": "Austin SFR Deals",
  "criteria": {
    "location": "Austin, TX",
    "property_type": "single_family",
    "price_max": 300000,
    "cap_rate_min": 8.0,
    "dscr_min": 1.25
  },
  "notification_frequency": "daily",
  "notification_methods": ["email", "push"],
  "is_active": true
}
```

### GET /api/v1/alerts
Get user's active alerts.

### PUT /api/v1/alerts/{alert_id}
Update alert criteria.

### DELETE /api/v1/alerts/{alert_id}
Delete alert.

## 📊 Analytics API

### GET /api/v1/analytics/portfolio
Get portfolio performance metrics.

**Response:**
```json
{
  "portfolio_value": 12400000.00,
  "total_properties": 45,
  "avg_cap_rate": 9.2,
  "monthly_cash_flow": 28450.00,
  "occupancy_rate": 94.7,
  "performance_vs_target": {
    "cash_flow": 12.1,
    "cap_rate": 8.3,
    "occupancy": 5.2
  },
  "geographic_distribution": {
    "Austin, TX": 35.5,
    "Dallas, TX": 28.2,
    "Houston, TX": 22.1,
    "San Antonio, TX": 14.2
  }
}
```

## ⚡ WebSocket API

### /ws/pipeline/{property_id}
Real-time pipeline updates and streaming insights.

**Message Types:**
- `pipeline_update`: Deal stage changes
- `analysis_progress`: Underwriting progress
- `document_processed`: Document analysis complete
- `memo_generated`: IC memo ready

## 🚨 Error Handling

### Standard Error Response Format
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data provided",
    "details": {
      "field": "purchase_price",
      "issue": "Must be a positive number greater than 0",
      "provided_value": -1000
    }
  },
  "request_id": "req_550e8400e29b41d4a716446655440000",
  "timestamp": "2023-12-01T12:00:00Z"
}
```

### HTTP Status Codes
- `200` - Success
- `201` - Created
- `204` - No Content
- `400` - Bad Request (client error)
- `401` - Unauthorized (authentication required)
- `403` - Forbidden (insufficient permissions)
- `404` - Not Found
- `422` - Unprocessable Entity (validation error)
- `429` - Too Many Requests (rate limited)
- `500` - Internal Server Error
- `502` - Bad Gateway
- `503` - Service Unavailable

### Error Codes
- `VALIDATION_ERROR` - Input validation failed
- `AUTHENTICATION_REQUIRED` - Valid authentication required
- `INSUFFICIENT_PERMISSIONS` - User lacks required permissions
- `RESOURCE_NOT_FOUND` - Requested resource doesn't exist
- `RATE_LIMIT_EXCEEDED` - Too many requests
- `PROCESSING_ERROR` - Error during data processing
- `EXTERNAL_SERVICE_ERROR` - Third-party service error

## 🔄 Rate Limiting

### Rate Limits by User Type
- **Free Users**: 100 requests per hour, 10 per minute
- **Basic Users**: 1,000 requests per hour, 50 per minute
- **Professional Users**: 5,000 requests per hour, 200 per minute
- **Enterprise Users**: 25,000 requests per hour, 1,000 per minute

### Rate Limit Headers
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1701432000
X-RateLimit-Policy: 1000;w=3600
```

## 📋 Request/Response Standards

### Common Request Headers
- `Authorization: Bearer <token>` - Authentication
- `Content-Type: application/json` - Request body format
- `Accept: application/json` - Response format preference
- `User-Agent: YieldScout-Client/1.0` - Client identification
- `X-Request-ID: <uuid>` - Request tracing

### Common Response Headers
- `Content-Type: application/json` - Response format
- `X-Request-ID: <uuid>` - Request correlation
- `X-Response-Time: 45.2ms` - Processing time
- `Cache-Control: max-age=300` - Caching directives
- `ETag: "abc123"` - Resource version

### Pagination Standards
All paginated endpoints follow this format:
```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total_count": 247,
    "total_pages": 13,
    "has_next": true,
    "has_prev": false
  }
}
```

### Timestamp Format
All timestamps use ISO 8601 format with UTC timezone:
`2023-12-01T12:00:00Z`

### Currency Format
All monetary values are represented as decimal numbers with 2 decimal places:
`250000.00` (represents $250,000.00)

This API specification provides a comprehensive foundation for building robust real estate investment analysis applications with YieldScout AI.