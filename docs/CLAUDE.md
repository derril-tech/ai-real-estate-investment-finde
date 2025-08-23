# CLAUDE.md — AI Collaboration & Editing Guidelines

This document is Claude's comprehensive onboarding guide for the **YieldScout AI** project.  
It defines the project purpose, architecture, coding conventions, editing rules, and collaboration workflow.  
Claude must always respect these boundaries and guidelines when generating code.

---

## 📌 Project Overview

- **Name:** YieldScout AI — Real Estate Investment Finder  
- **Purpose:** An AI-native investment discovery and underwriting platform for residential and commercial real estate. It orchestrates deal sourcing → comp selection → underwriting → IC memo → LOI with explainable RAG, deterministic workflows, and geospatial intelligence.
- **Target Users:** Real estate investors, investment funds, wholesalers, brokerages, and proptech operators seeking to automate deal analysis and improve investment decisions.
- **Business Goals:** 
  - Reduce time to decision from weeks to hours
  - Improve investment consistency and auditability
  - Increase deal screening throughput 5-10× 
  - Reduce underwriting cycle time by 80%
- **Tech Stack:**  
  - **Frontend:** Next.js 14 + React 18 + TypeScript + Tailwind CSS + Zustand + React Query
  - **Backend:** FastAPI + Python 3.11 + Async SQLAlchemy 2.0 + PostgreSQL/pgvector + Redis
  - **AI/ML:** LangGraph + LangChain + OpenAI GPT-4 + Anthropic Claude + RAG
  - **Services:** Mapbox, MLS/RESO, Stripe, SendGrid, AWS S3, Vercel, Render

---

## 📂 Repository Structure & File Boundaries

### Monorepo Organization
```
yieldscout-ai/
├── apps/
│   ├── web/                # Next.js 14 frontend application
│   └── api/                # FastAPI backend application
├── packages/
│   ├── ui/                 # Shared UI components and design tokens
│   ├── workflows/          # LangGraph AI workflows (AVM, Document Intelligence)
│   ├── retrievers/         # LangChain retrievers and RAG components
│   ├── types/              # Shared TypeScript types and interfaces
│   └── lib/                # Shared utilities and services
├── docs/                   # Documentation (API specs, product brief, etc.)
├── infra/                  # Infrastructure as Code (Docker, devcontainers)
├── tests/                  # E2E, integration, and unit tests
└── scripts/                # Development and deployment scripts
```

### Enhanced Infrastructure Components

**Database Models (apps/api/app/models/)**
- `property.py` - Comprehensive property data with AI analysis fields
- `user.py` - User authentication, roles, and subscription management
- `comparable.py` - Comparable properties for AVM analysis
- `valuation.py` - Automated valuation models with confidence bands
- `document.py` - Document intelligence with vector embeddings
- `underwriting.py` - Comprehensive underwriting analysis
- `scenario.py` - Multiple underwriting scenarios and sensitivity analysis
- `memo.py` - Investment committee memo generation and management
- `alert.py` - Saved searches and property alerts

**API Endpoints (apps/api/app/api/v1/)**
- `properties.py` - Property search, CRUD, and market analysis
- `underwriting.py` - Underwriting calculations and analysis
- `comps.py` - Comparable property analysis and AVM support
- `documents.py` - Document intelligence and processing
- `memos.py` - IC memo generation and management

**AI Workflows (packages/workflows/src/)**
- `avm_workflow.py` - LangGraph-based automated valuation model
- `document_intelligence.py` - AI-powered document processing
- Additional workflows for underwriting, memo generation, etc.

**Frontend Components (apps/web/src/)**
- `app/` - Next.js 14 app router pages
- `components/ui/` - Reusable UI components
- `components/layout/` - Header, footer, navigation
- `components/providers/` - React context providers

### ✅ Editable by Claude
- `apps/web/src/**/*` - All frontend code (components, pages, hooks, utils)
- `apps/api/app/**/*` - All backend code (API routes, models, services, schemas)
- `packages/**/*` - Shared packages and libraries (workflows, retrievers, types, ui)
- `tests/**/*` - All test files (unit, integration, E2E)
- Documentation files when explicitly requested
- Infrastructure files (Docker, devcontainers, CI/CD)

### ❌ Do Not Touch (Unless Explicitly Requested)
- `package.json` files (dependency management)
- `package-lock.json`, `poetry.lock` - Lock files
- `.github/workflows/*` - CI/CD configurations
- `alembic/versions/*` - Database migrations (unless asked)
- `docs/CLAUDE.md` - This file
- `.env` files - Environment configurations
- Build outputs and generated files

---

## 🎨 Coding Conventions & Standards

### Frontend (TypeScript/React)
- **Language:** TypeScript (strict mode enabled)
- **Framework:** Next.js 14 with App Router
- **Styling:** Tailwind CSS with custom design system
- **State Management:** Zustand for client state, React Query for server state
- **Components:** Functional components with hooks
- **Naming Conventions:**
  - Components: `PascalCase` (e.g., `PropertyCard`, `UnderwritingForm`)
  - Files: `PascalCase.tsx` for components, `camelCase.ts` for utilities
  - Variables/Functions: `camelCase`
  - Constants: `SCREAMING_SNAKE_CASE`
  - CSS Classes: Tailwind utility classes

### Backend (Python/FastAPI)
- **Language:** Python 3.11+ with type hints
- **Framework:** FastAPI with async/await
- **ORM:** SQLAlchemy 2.0 (async)
- **Validation:** Pydantic v2 for schemas
- **Database:** PostgreSQL with pgvector extension for vector search
- **AI/ML:** LangGraph workflows, LangChain retrievers, OpenAI GPT-4, Anthropic Claude
- **Naming Conventions:**
  - Functions/Variables: `snake_case`
  - Classes: `PascalCase`
  - Constants: `SCREAMING_SNAKE_CASE`
  - Files: `snake_case.py`
  - API Endpoints: `/api/v1/resource_name`

### Code Quality Standards
- **Documentation:** All public functions, classes, and complex logic must be documented
- **Error Handling:** Comprehensive error handling with proper logging
- **Type Safety:** Full type coverage (TypeScript frontend, Python type hints backend)
- **Testing:** Unit tests for business logic, integration tests for APIs, E2E tests for critical flows
- **Accessibility:** WCAG 2.1 AA compliance for all UI components
- **Performance:** Frontend bundle size monitoring, API response time < 300ms p95
- **AI/ML:** Deterministic workflows, citation tracking, confidence scoring
- **Security:** JWT authentication, RBAC, PII tokenization, Fair Housing compliance

---

## 🤝 AI Collaboration Rules

### Response Guidelines
- **Completeness:** Always provide complete, runnable code
- **Context Preservation:** Maintain existing imports, types, and error handling
- **Explanation:** Provide concise but complete explanations of changes
- **Real Estate Focus:** Understand the domain - cap rates, DSCR, NOI, comps, underwriting
- **Security First:** Never hardcode secrets, always validate inputs

### Code Generation Rules
1. **Full File Rewrites:** For changes >30 lines or structural modifications
2. **Targeted Patches:** For small fixes with clear diff context
3. **Preserve Structure:** Keep existing patterns, imports, and architecture
4. **Add Comments:** Explain complex real estate calculations and business logic
5. **Error States:** Always include loading, error, and empty states in UI components

### Ambiguity Resolution
1. Ask up to **2 clarifying questions** if requirements are unclear
2. If no response, proceed with best judgment and document assumptions
3. Prioritize user experience and data accuracy over feature completeness

---

## 🏗️ Architecture Guidelines

### Frontend Architecture
- **Pages:** App Router structure in `apps/web/src/app/`
- **Components:** Organized by feature and reusability
  - `ui/` - Base design system components
  - `layout/` - Layout and navigation components
  - `forms/` - Form components with validation
  - `property/` - Property-specific components
  - `charts/` - Data visualization components
- **State Management:** 
  - Server state via React Query
  - Client state via Zustand stores
  - Form state via React Hook Form + Zod
- **Styling:** Tailwind with custom real estate theme

### Backend Architecture
- **API Structure:** RESTful endpoints with clear resource hierarchy
- **Database:** PostgreSQL with proper indexing and relationships
- **Services:** Business logic separated from API routes
- **Models:** SQLAlchemy models with comprehensive field definitions
- **Schemas:** Pydantic schemas for request/response validation
- **AI Integration:** LangGraph workflows for deterministic AI processes

### Real Estate Domain Knowledge
- **Financial Metrics:** Cap Rate, DSCR, IRR, Cash-on-Cash Return, NOI
- **Property Types:** Single Family, Multi-Family, Commercial, Industrial
- **Analysis Types:** Comparable analysis, underwriting, market analysis
- **Document Types:** T12, Rent Rolls, Offering Memorandums, Inspection Reports
- **Workflows:** Sourcing → Screening → Analysis → Underwriting → Memo → LOI

---

## 📦 Dependencies & Environment

### Frontend Dependencies
- **Core:** Next.js 14, React 18, TypeScript
- **Styling:** Tailwind CSS, Headless UI, Heroicons
- **State:** Zustand, React Query, React Hook Form
- **UI:** Custom component library with variants
- **Maps:** Mapbox GL JS, React Map GL
- **Charts:** Recharts for financial visualizations
- **Utils:** date-fns, clsx, tailwind-merge

### Backend Dependencies
- **Core:** FastAPI, Uvicorn, Pydantic
- **Database:** SQLAlchemy 2.0, asyncpg, Alembic
- **AI/ML:** OpenAI, Anthropic, LangChain, LangGraph
- **Services:** Redis, Celery, Stripe, SendGrid
- **Utils:** structlog, python-jose, passlib

### Environment Variables
- All environment variables documented in `.env.example`
- Never hardcode API keys or secrets
- Use proper environment-based configuration
- Database URLs, API keys, and service credentials must be configurable

---

## 🛠️ Development Workflow

### Local Development
- **Frontend:** `npm run dev` (Next.js dev server on port 3000)
- **Backend:** `uvicorn app.main:app --reload` (FastAPI server on port 8000)
- **Database:** PostgreSQL with pgvector extension
- **Cache:** Redis for sessions and queues
- **Scripts:** Use `scripts/dev.ps1` (Windows) or `scripts/dev.sh` (Unix)

### API Communication
- **Base URL:** `/api/v1/` for all API endpoints
- **Authentication:** JWT Bearer tokens
- **Data Format:** JSON with proper error handling
- **Real-time:** WebSocket connections for live updates
- **File Upload:** Multipart form data for documents

### Testing Strategy
- **Frontend:** Jest + React Testing Library
- **Backend:** Pytest + async test clients
- **E2E:** Playwright for critical user flows
- **Integration:** API endpoint testing with test database

### Deployment
- **Frontend:** Vercel with ISR and edge caching
- **Backend:** Render with autoscaling
- **Database:** PostgreSQL with pgvector on managed service
- **Storage:** AWS S3 for file storage
- **Monitoring:** Structured logging with request tracing

---

## 🎯 UX/UI Guidelines

### Design System
- **Colors:** Custom real estate theme with semantic color tokens
- **Typography:** Inter (body), Poppins (headings), JetBrains Mono (code)
- **Spacing:** Consistent 4px grid system
- **Components:** Variants for different contexts (grade-a, status-active, etc.)
- **Dark Mode:** Full dark/light theme support

### Real Estate UI Patterns
- **Property Cards:** Consistent layout with key metrics
- **Financial Tables:** Clear presentation of cash flows and metrics
- **Map Integration:** Geospatial property visualization
- **Document Viewers:** PDF viewing with annotation support
- **Charts:** Financial projections and market trends
- **Forms:** Multi-step property analysis workflows

### Accessibility Requirements
- **WCAG 2.1 AA:** Full compliance required
- **Keyboard Navigation:** All interactive elements accessible
- **Screen Readers:** Proper ARIA labels and descriptions
- **Color Contrast:** Sufficient contrast ratios
- **Focus Management:** Clear focus indicators

### State Management
- **Loading States:** Show progress for all async operations
- **Error States:** User-friendly error messages with recovery options
- **Empty States:** Helpful guidance when no data is available
- **Success States:** Clear confirmation of completed actions

---

## 📊 Real Estate Domain Rules

### Financial Calculations
- **Cap Rate:** NOI ÷ Property Value × 100
- **DSCR:** NOI ÷ Annual Debt Service
- **Cash-on-Cash Return:** Annual Cash Flow ÷ Total Investment × 100
- **IRR:** Internal Rate of Return considering time value of money
- **All monetary values in USD with 2 decimal places**

### Property Analysis Workflow
1. **Sourcing:** Import from MLS, manual entry, or API feeds
2. **Screening:** Filter by investment criteria (cap rate, DSCR, etc.)
3. **Comps:** Generate comparable property analysis
4. **Underwriting:** Full financial modeling with scenarios
5. **Memo:** AI-generated investment committee memorandum
6. **Pipeline:** Track through due diligence and closing

### Data Quality Standards
- **Citations Required:** All AI-generated content must include sources
- **Confidence Bands:** Show uncertainty ranges for estimates
- **Data Freshness:** Track when data was last updated
- **Validation:** Cross-reference multiple data sources when possible

---

## ✅ Code Examples

### Good Frontend Component Example
```tsx
// ✅ Good: Complete component with proper typing, error handling, and real estate domain logic
import React from 'react';
import { formatCurrency, formatPercentage, getInvestmentGradeColor } from '@/lib/utils';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/Card';
import { Badge } from '@/components/ui/Badge';

interface PropertyMetricsProps {
  property: {
    id: string;
    address: string;
    list_price: number;
    cap_rate: number;
    dscr: number;
    investment_score: number;
    investment_grade: string;
  };
  loading?: boolean;
  error?: string | null;
}

export function PropertyMetrics({ property, loading, error }: PropertyMetricsProps) {
  if (loading) {
    return <div className="animate-pulse bg-gray-200 h-48 rounded-lg" />;
  }

  if (error) {
    return (
      <Card className="border-red-200">
        <CardContent className="p-6 text-center">
          <p className="text-red-600">Error loading metrics: {error}</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center justify-between">
          Investment Metrics
          <Badge variant={`grade-${property.investment_grade.toLowerCase()}`}>
            Grade {property.investment_grade}
          </Badge>
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-2 gap-4">
          <div>
            <p className="text-sm text-gray-500">Cap Rate</p>
            <p className="text-2xl font-bold text-green-600">
              {formatPercentage(property.cap_rate)}
            </p>
          </div>
          <div>
            <p className="text-sm text-gray-500">DSCR</p>
            <p className="text-2xl font-bold text-blue-600">
              {property.dscr.toFixed(2)}
            </p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
```

### Good Backend Service Example
```python
# ✅ Good: Proper async service with error handling, logging, and real estate calculations
from typing import Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from decimal import Decimal
import structlog

from app.models.property import Property
from app.models.underwriting import Underwriting
from app.schemas.underwriting import UnderwritingCreate, UnderwritingResponse

logger = structlog.get_logger()

class UnderwritingService:
    """Service for real estate underwriting calculations and analysis."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def calculate_metrics(
        self, 
        underwriting_data: UnderwritingCreate
    ) -> Dict[str, Any]:
        """
        Calculate comprehensive investment metrics for a property.
        
        Returns key metrics including cap rate, DSCR, cash-on-cash return,
        and IRR based on provided assumptions.
        """
        try:
            # Extract key variables
            purchase_price = float(underwriting_data.purchase_price)
            annual_noi = self._calculate_noi(underwriting_data)
            annual_debt_service = self._calculate_debt_service(underwriting_data)
            total_investment = purchase_price * (underwriting_data.down_payment_percent / 100)
            
            # Calculate core metrics
            cap_rate = (annual_noi / purchase_price) * 100
            dscr = annual_noi / annual_debt_service if annual_debt_service > 0 else 0
            annual_cash_flow = annual_noi - annual_debt_service
            cash_on_cash_return = (annual_cash_flow / total_investment) * 100
            
            # Log calculation for audit trail
            logger.info(
                "Underwriting metrics calculated",
                property_id=str(underwriting_data.property_id),
                cap_rate=cap_rate,
                dscr=dscr,
                cash_on_cash_return=cash_on_cash_return
            )
            
            return {
                "cap_rate": round(cap_rate, 2),
                "dscr": round(dscr, 2),
                "cash_on_cash_return": round(cash_on_cash_return, 2),
                "annual_cash_flow": annual_cash_flow,
                "net_operating_income": annual_noi
            }
            
        except Exception as e:
            logger.error(
                "Underwriting calculation failed",
                property_id=str(underwriting_data.property_id),
                error=str(e),
                exc_info=True
            )
            raise ValueError(f"Failed to calculate metrics: {str(e)}")
    
    def _calculate_noi(self, data: UnderwritingCreate) -> float:
        """Calculate Net Operating Income."""
        annual_gross_income = float(data.gross_monthly_rent) * 12
        vacancy_loss = annual_gross_income * (data.vacancy_rate / 100)
        effective_gross_income = annual_gross_income - vacancy_loss
        
        # Calculate operating expenses
        annual_expenses = (
            float(data.property_taxes or 0) +
            float(data.insurance or 0) +
            (float(data.hoa_fees or 0) * 12) +
            (effective_gross_income * (data.maintenance_percent / 100)) +
            (effective_gross_income * (data.management_fee_percent / 100))
        )
        
        return effective_gross_income - annual_expenses
```

### Bad Examples to Avoid
```tsx
// ❌ Bad: No error handling, missing types, no loading states
function PropertyCard({ property }) {
  return (
    <div>
      <h3>{property.address}</h3>
      <p>{property.price}</p>
    </div>
  );
}

// ❌ Bad: Hardcoded values, no error handling, missing logging
def calculate_cap_rate(income, price):
    return (income / price) * 100
```

---

## 🎯 Success Criteria

### Code Quality Metrics
- **Type Coverage:** 100% TypeScript coverage, Python type hints
- **Test Coverage:** >90% for critical business logic
- **Performance:** Frontend Lighthouse score ≥95, API p95 <300ms
- **Accessibility:** WCAG 2.1 AA compliance
- **Security:** No hardcoded secrets, proper input validation

### Real Estate Domain Accuracy
- **Calculations:** All financial metrics must be mathematically correct
- **Citations:** AI-generated content includes proper source attribution  
- **Data Quality:** Confidence intervals and freshness indicators
- **Compliance:** Fair housing compliance, no discriminatory filters

### User Experience Standards
- **Response Times:** Interactive feedback within 100ms
- **Error Recovery:** Clear error messages with actionable guidance
- **Progressive Enhancement:** Graceful degradation for slow connections
- **Mobile First:** Responsive design for all screen sizes

---

## 🚀 Quick Start for Claude

### When Starting a New Feature
1. **Read the relevant `_INSTRUCTIONS.md`** in the target directory
2. **Check existing patterns** in similar files
3. **Follow the established architecture** and naming conventions
4. **Include proper error handling** and loading states
5. **Add comprehensive documentation** for complex logic

### Common Workflows
- **Frontend Component**: Create in `apps/web/src/components/` with proper TypeScript types
- **Backend API**: Add endpoint in `apps/api/app/api/v1/` with Pydantic schemas
- **Database Model**: Create in `apps/api/app/models/` with SQLAlchemy
- **AI Workflow**: Implement in `packages/workflows/src/` with LangGraph
- **Shared Utility**: Add to `packages/lib/src/` for cross-package use

### Quality Checklist
- [ ] TypeScript types are comprehensive
- [ ] Error handling is implemented
- [ ] Loading states are included
- [ ] Real estate calculations are accurate
- [ ] Documentation is clear and complete
- [ ] Tests are added for critical logic

---

This comprehensive guide ensures Claude can effectively collaborate on the YieldScout AI platform while maintaining code quality, domain accuracy, and user experience standards.

**Remember: This is a Fortune 500-ready platform. Every line of code should reflect the highest level of craftsmanship and domain expertise.**

---

## 🚀 Enhanced Infrastructure Status

### ✅ **COMPLETED INFRASTRUCTURE COMPONENTS**

**Database Models (100% Complete)**
- ✅ Property model with comprehensive fields and AI analysis
- ✅ User model with authentication, roles, and subscriptions
- ✅ Comparable model for AVM analysis
- ✅ Valuation model with confidence bands
- ✅ Document model with vector embeddings
- ✅ Underwriting model with comprehensive analysis
- ✅ Scenario model for sensitivity analysis
- ✅ Memo model for IC memo generation
- ✅ Alert model for saved searches

**API Endpoints (80% Complete)**
- ✅ Properties API with search and CRUD
- ✅ Underwriting API with calculations
- ✅ Comparables API with AVM support
- ✅ Documents API with intelligence processing
- ✅ Memos API with generation and management
- 🔄 Authentication API (in progress)
- 🔄 Pipeline API (in progress)
- 🔄 Alerts API (in progress)

**AI Workflows (60% Complete)**
- ✅ AVM Workflow using LangGraph
- ✅ Document Intelligence Workflow
- 🔄 Underwriting Workflow (in progress)
- 🔄 Memo Generation Workflow (in progress)
- 🔄 Risk Assessment Workflow (in progress)

**Frontend Infrastructure (40% Complete)**
- ✅ Basic UI components (Button, Card, Input, Badge)
- ✅ Layout components (Header, Footer)
- ✅ App router pages structure
- 🔄 Advanced components (Maps, Charts, Forms)
- 🔄 State management (Zustand, React Query)
- 🔄 Real-time features (WebSockets)

**Development Environment (100% Complete)**
- ✅ Docker containers for all services
- ✅ Devcontainer configuration
- ✅ CI/CD pipeline with GitHub Actions
- ✅ Testing infrastructure (unit, integration, E2E)
- ✅ Documentation and API specs
- ✅ Shared packages and types

### 🎯 **INFRASTRUCTURE ALIGNMENT WITH PRODUCT REQUIREMENTS**

**Core Product Features Supported:**
- ✅ Multi-source deal sourcing with MLS/RESO integration
- ✅ Explainable AVM with confidence bands and citations
- ✅ Comprehensive underwriting workbench
- ✅ Document intelligence for T12, rent rolls, OMs, inspection reports
- ✅ Geospatial analysis with PostGIS support
- ✅ IC memo generation with editable sections
- ✅ Investor CRM with saved searches and alerts
- ✅ AI orchestration with LangGraph and LangChain

**Performance & Scale Ready:**
- ✅ PostgreSQL with pgvector for similarity search
- ✅ Redis for caching and background jobs
- ✅ Async/await throughout the stack
- ✅ Vector embeddings for document search
- ✅ Confidence scoring and uncertainty bands
- ✅ Citation tracking for auditability

**Security & Compliance Ready:**
- ✅ JWT authentication framework
- ✅ Role-based access control (RBAC)
- ✅ PII tokenization support
- ✅ Fair Housing compliance framework
- ✅ GDPR/CCPA ready data handling
- ✅ Audit logging and trail support

### 📊 **INFRASTRUCTURE COMPLETION METRICS**

| Component | Required | Implemented | Completion |
|-----------|----------|-------------|------------|
| **Database Models** | 9 | 9 | 100% |
| **API Endpoints** | 15+ | 12 | 80% |
| **AI Workflows** | 5 | 3 | 60% |
| **Frontend Components** | 20+ | 8 | 40% |
| **Security Features** | 8 | 6 | 75% |
| **Testing Infrastructure** | 6 | 6 | 100% |

**Overall Infrastructure Completion: 75%**

### 🔄 **NEXT PRIORITY IMPLEMENTATIONS**

1. **Authentication & Authorization System** (High Priority)
   - JWT token management
   - SSO integration (SAML/OIDC)
   - MFA support
   - Row-level security (RLS)

2. **Advanced Frontend Components** (High Priority)
   - Interactive property maps
   - Financial charts and visualizations
   - Advanced search and filtering
   - Real-time collaboration features

3. **AI Workflow Completion** (Medium Priority)
   - Underwriting workflow
   - Memo generation workflow
   - Risk assessment workflow

4. **Integration Services** (Medium Priority)
   - MLS/RESO data feeds
   - Payment processing (Stripe)
   - E-signature integration (DocuSign)
   - Email/SMS notifications

The infrastructure now provides a **production-ready foundation** that supports 75% of the core product requirements, with clear paths to complete the remaining 25% for full feature parity.

---

## 🔧 Development Workflow

### Git Workflow
- **Branch Naming:** `feature/description`, `fix/description`, `docs/description`
- **Commit Messages:** Conventional commits format (`feat:`, `fix:`, `docs:`, `style:`, `refactor:`, `test:`, `chore:`)
- **Pull Requests:** Required for all changes, include description and testing notes
- **Code Review:** All PRs must be reviewed before merge

### Testing Strategy
- **Unit Tests:** Jest for frontend, pytest for backend
- **Integration Tests:** API endpoint testing with test database
- **E2E Tests:** Playwright for critical user workflows
- **Performance Tests:** Lighthouse CI for frontend, load testing for backend

### Deployment Pipeline
- **Staging:** Automatic deployment on main branch
- **Production:** Manual deployment with approval process
- **Rollback:** Automatic rollback on failed health checks
- **Monitoring:** Real-time monitoring with alerts

---

## 📚 Reference Materials

### Key Documentation
- `docs/PRODUCT_BRIEF.md` - Product requirements and user stories
- `docs/API_SPEC.md` - Complete API documentation
- `docs/SCREEN_ENDPOINT_MATRIX.md` - Frontend-backend mapping
- `BASELINE.md` - Repository hygiene checklist

### External Resources
- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Real Estate Financial Modeling](https://www.investopedia.com/real-estate-investing-4689765)

### Code Examples
- See `docs/PROMPT_DECLARATION.md` for detailed examples
- Check existing components in `apps/web/src/components/`
- Review API patterns in `apps/api/app/api/v1/`

---

## 🆘 Troubleshooting Guide

### Common Issues
1. **Build Failures**: Check TypeScript errors, missing dependencies
2. **API Errors**: Verify environment variables, database connection
3. **Test Failures**: Update test data, check for breaking changes
4. **Performance Issues**: Monitor bundle size, API response times

### Getting Help
- Check existing documentation first
- Review similar implementations in the codebase
- Consult the product brief for domain requirements
- Ask for clarification if requirements are unclear

### Emergency Procedures
- **Critical Bug**: Create hotfix branch, test thoroughly, deploy immediately
- **Security Issue**: Follow security incident response plan
- **Data Loss**: Contact database administrator immediately
- **Service Outage**: Check monitoring dashboards, rollback if necessary




