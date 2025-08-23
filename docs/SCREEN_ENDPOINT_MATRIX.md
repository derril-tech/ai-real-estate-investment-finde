# Screen ↔ Endpoint ↔ DTO Matrix

This document maps frontend screens to backend endpoints and data transfer objects (DTOs) to ensure proper alignment between UI and API.

## Overview

| Screen | Endpoint | DTO | Status |
|--------|----------|-----|--------|
| Home | `/` | - | ✅ |
| About | `/about` | - | ✅ |
| Dashboard | `/api/v1/dashboard` | `DashboardResponse` | ✅ |
| Properties Search | `/api/v1/properties/search` | `PropertySearchResponse` | ✅ |
| Property Details | `/api/v1/properties/{id}` | `PropertyResponse` | ✅ |
| Comp Studio | `/api/v1/comps/{property_id}/comps` | `ComparableListResponse` | ✅ |
| Underwriting | `/api/v1/underwriting/analyze` | `UnderwritingResponse` | ✅ |
| Document Intelligence | `/api/v1/documents/ingest` | `DocumentUploadResponse` | ✅ |
| IC Memo Builder | `/api/v1/memos/{property_id}` | `MemoResponse` | ✅ |
| Analytics | `/api/v1/analytics/market/{id}` | `MarketAnalyticsResponse` | ✅ |
| Pipeline | `/api/v1/pipeline` | `PipelineResponse` | 🔄 |

## Detailed Mapping

### 1. Home Page (`/`)
**Purpose**: Landing page with product overview and call-to-action

**Components**:
- Hero section with value proposition
- Feature highlights
- Statistics and social proof
- Call-to-action buttons

**No API calls required** - Static content

---

### 2. Dashboard (`/dashboard`)
**Purpose**: Overview of user's portfolio, recent activity, and quick actions

**API Endpoints**:
- `GET /api/v1/dashboard` - Dashboard summary data
- `GET /api/v1/properties/recent` - Recently viewed properties
- `GET /api/v1/underwriting/recent` - Recent underwriting analyses

**DTOs**:
```typescript
interface DashboardResponse {
  summary: {
    total_properties: number;
    active_deals: number;
    portfolio_value: number;
    monthly_returns: number;
  };
  recent_activity: ActivityItem[];
  quick_actions: QuickAction[];
}

interface ActivityItem {
  id: string;
  type: 'property_viewed' | 'underwriting_completed' | 'memo_generated';
  title: string;
  description: string;
  timestamp: string;
  link: string;
}
```

---

### 3. Properties Search (`/properties`)
**Purpose**: Search and filter properties with map view and results list

**API Endpoints**:
- `GET /api/v1/properties/search` - Property search with filters
- `GET /api/v1/properties/{id}` - Property details
- `POST /api/v1/properties/{id}/comps` - Get comparables

**DTOs**:
```typescript
interface PropertySearchResponse {
  properties: Property[];
  pagination: {
    page: number;
    limit: number;
    total: number;
    pages: number;
  };
  filters: PropertySearchFilters;
}

interface PropertyResponse {
  id: string;
  address: string;
  property_type: PropertyType;
  listing_price: number;
  sqft: number;
  beds: number;
  baths: number;
  coordinates: Coordinates;
  images: string[];
  status: PropertyStatus;
  // ... other fields
}
```

**Query Parameters**:
- `location` - Address, city, or coordinates
- `property_type` - Property type filter
- `price_min/max` - Price range
- `sqft_min/max` - Square footage range
- `beds_min/max` - Bedroom range
- `baths_min/max` - Bathroom range
- `cap_rate_min/max` - Cap rate range
- `dscr_min` - Minimum DSCR
- `radius` - Search radius in miles

---

### 4. Property Details (`/properties/{id}`)
**Purpose**: Detailed property view with analysis, comps, and underwriting

**API Endpoints**:
- `GET /api/v1/properties/{id}` - Property details
- `GET /api/v1/properties/{id}/comps` - Comparables analysis
- `GET /api/v1/properties/{id}/valuation` - AVM and valuation
- `GET /api/v1/properties/{id}/documents` - Property documents

**DTOs**:
```typescript
interface PropertyDetailsResponse {
  property: Property;
  comps: Comparable[];
  valuation: Valuation;
  documents: Document[];
  underwriting?: Underwriting;
}
```

---

### 5. Underwriting (`/underwriting`)
**Purpose**: Financial modeling and analysis tools

**API Endpoints**:
- `GET /api/v1/underwriting` - List underwriting analyses
- `POST /api/v1/underwriting` - Create new underwriting
- `GET /api/v1/underwriting/{id}` - Get underwriting details
- `PUT /api/v1/underwriting/{id}` - Update underwriting
- `POST /api/v1/underwriting/{id}/scenarios` - Add scenario analysis

**DTOs**:
```typescript
interface UnderwritingResponse {
  id: string;
  property_id: string;
  status: UnderwritingStatus;
  inputs: UnderwritingInputs;
  outputs: UnderwritingOutputs;
  scenarios: UnderwritingScenario[];
  sensitivity_analysis: SensitivityAnalysis;
  created_at: string;
  updated_at: string;
}

interface UnderwritingInputs {
  purchase_price: number;
  down_payment_percent: number;
  interest_rate: number;
  loan_term_years: number;
  monthly_rent: number;
  // ... other financial inputs
}

interface UnderwritingOutputs {
  loan_amount: number;
  monthly_payment: number;
  dscr: number;
  cash_on_cash: number;
  irr: number;
  cap_rate: number;
  // ... other financial outputs
}
```

---

### 6. Analytics (`/analytics`)
**Purpose**: Market analysis, trends, and portfolio performance

**API Endpoints**:
- `GET /api/v1/analytics/market/{id}` - Market analytics
- `GET /api/v1/analytics/portfolio` - Portfolio performance
- `GET /api/v1/analytics/trends` - Market trends

**DTOs**:
```typescript
interface MarketAnalyticsResponse {
  market_id: string;
  market_name: string;
  analysis_date: string;
  metrics: MarketMetrics;
  forecasts: MarketForecasts;
  risk_factors: RiskFactor[];
}

interface MarketMetrics {
  median_price: number;
  price_trend: string;
  inventory: number;
  days_on_market: number;
  cap_rate_range: {
    min: number;
    max: number;
    avg: number;
  };
  rent_growth: string;
}
```

---

### 7. Pipeline (`/pipeline`)
**Purpose**: Deal pipeline management and task tracking

**API Endpoints**:
- `GET /api/v1/pipeline` - Pipeline overview
- `GET /api/v1/pipeline/stages` - Pipeline stages
- `POST /api/v1/pipeline/properties` - Add property to pipeline
- `PUT /api/v1/pipeline/properties/{id}/stage` - Move property between stages

**DTOs**:
```typescript
interface PipelineResponse {
  stages: PipelineStage[];
  properties: PipelineProperty[];
  tasks: PipelineTask[];
}

interface PipelineStage {
  id: string;
  name: string;
  properties: PipelineProperty[];
  order: number;
}

interface PipelineProperty {
  id: string;
  property_id: string;
  stage_id: string;
  status: PipelineStatus;
  added_at: string;
  moved_at: string;
  notes?: string;
}
```

---

## Authentication & Authorization

All API endpoints require authentication via JWT tokens:

**Headers**:
```
Authorization: Bearer <jwt_token>
Content-Type: application/json
```

**Error Responses**:
```typescript
interface ApiError {
  code: string;
  message: string;
  details?: any;
  request_id?: string;
}
```

Common error codes:
- `401` - Unauthorized (invalid/missing token)
- `403` - Forbidden (insufficient permissions)
- `404` - Not found
- `422` - Validation error
- `500` - Internal server error

---

## WebSocket Endpoints

For real-time updates:

- `/ws/underwriting/{id}` - Real-time underwriting progress
- `/ws/pipeline` - Pipeline updates
- `/ws/notifications` - User notifications

---

### 8. About Page (`/about`)
**Purpose**: Company information, mission, and team details

**Components**:
- Company overview and mission
- Team member profiles
- Technology stack information
- Contact information

**No API calls required** - Static content

---

### 9. Comp Studio (`/properties/{id}/comparables`)
**Purpose**: Advanced comparable property analysis with AI-powered adjustments

**API Endpoints**:
- `GET /api/v1/comps/{property_id}/comps` - Get comparable properties
- `POST /api/v1/comps/{property_id}/comps` - Find and analyze comparables
- `POST /api/v1/comps/{comp_id}/adjustments` - Calculate adjustments

**DTOs**:
```typescript
interface ComparableListResponse {
  comparables: Comparable[];
  total: number;
  property_id: string;
}

interface Comparable {
  id: string;
  subject_property_id: string;
  comp_address: string;
  comp_type: 'sale' | 'rental' | 'listing' | 'off_market';
  sale_price: number;
  square_feet: number;
  bedrooms: number;
  bathrooms: number;
  distance_meters: number;
  similarity_score: number;
  adjustments: ComparableAdjustments;
  adjusted_price: number;
  confidence_score: number;
  evidence: ComparableEvidence;
}
```

**UI Components**:
- Interactive map with subject property and comps
- Comparable properties grid with photos
- Adjustment calculator with AI explanations
- Confidence scoring and methodology display

---

### 10. Document Intelligence (`/properties/{id}/documents`)
**Purpose**: AI-powered document processing and analysis for T12s, rent rolls, OMs, inspection reports

**API Endpoints**:
- `POST /api/v1/documents/ingest` - Upload and process documents
- `GET /api/v1/documents/{property_id}/documents` - Get property documents
- `GET /api/v1/documents/documents/{document_id}` - Get document details
- `GET /api/v1/documents/documents/{document_id}/extracted-data` - Get extracted data
- `GET /api/v1/documents/documents/{document_id}/kpis` - Get document KPIs
- `GET /api/v1/documents/documents/{document_id}/anomalies` - Get anomalies

**DTOs**:
```typescript
interface DocumentUploadResponse {
  document: Document;
  processing_status: 'started' | 'processing' | 'completed' | 'failed';
  extracted_data: any | null;
  message: string;
}

interface Document {
  id: string;
  property_id: string;
  document_type: DocumentType;
  title: string;
  filename: string;
  file_size: number;
  url: string;
  status: DocumentStatus;
  structured_data: any;
  kpis: DocumentKPIs;
  anomalies: DocumentAnomaly[];
  citations: Citation[];
  confidence_scores: ConfidenceScores;
}
```

**UI Components**:
- Document upload interface with drag & drop
- Document type classification
- Extracted data visualization
- KPI dashboard with charts
- Anomaly detection alerts
- Citation tracking and verification

---

### 11. IC Memo Builder (`/properties/{id}/memo`)
**Purpose**: AI-generated Investment Committee memos with citations and editable sections

**API Endpoints**:
- `POST /api/v1/memos/{property_id}` - Generate IC memo
- `GET /api/v1/memos/{property_id}/memos` - Get property memos
- `GET /api/v1/memos/memos/{memo_id}` - Get specific memo
- `GET /api/v1/memos/memos/{memo_id}/sections/{section}` - Get memo section
- `POST /api/v1/memos/memos/{memo_id}/export` - Export memo
- `POST /api/v1/memos/memos/{memo_id}/review` - Review and approve memo

**DTOs**:
```typescript
interface MemoResponse {
  id: string;
  property_id: string;
  title: string;
  version: number;
  status: MemoStatus;
  sections_json: MemoSections;
  key_metrics: MemoMetrics;
  citations_json: Citation[];
  pdf_url: string | null;
  ai_generated: boolean;
  created_at: string;
}

interface MemoSections {
  executive_summary: MemoSection;
  property_overview: MemoSection;
  market_analysis: MemoSection;
  financial_analysis: MemoSection;
  comparable_analysis: MemoSection;
  risk_assessment: MemoSection;
  recommendation: MemoSection;
}
```

**UI Components**:
- Memo template selection
- Section-by-section editor
- AI generation controls
- Citation management
- Review and approval workflow
- PDF export functionality

---

## Status Legend

- ✅ **Complete** - Endpoint and DTO implemented
- ⏳ **In Progress** - Partially implemented
- ❌ **Missing** - Not yet implemented
- 🔄 **Needs Update** - Requires modification

---

## Next Steps

1. **Complete missing endpoints** - Pipeline, documents, memos
2. **Add WebSocket support** - Real-time updates
3. **Implement caching** - Redis for performance
4. **Add rate limiting** - API protection
5. **Enhance error handling** - Better user feedback
