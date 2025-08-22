# Repository Map - YieldScout AI

This document provides a comprehensive overview of the YieldScout AI repository structure, explaining the purpose and organization of each folder and file.

## 📁 Root Structure

```
yieldscout-ai/
├── apps/                    # Application packages (monorepo structure)
│   ├── web/                # Next.js 14 frontend application
│   └── api/                # FastAPI backend application
├── packages/               # Shared packages and libraries
│   ├── ui/                 # Shared UI components library
│   ├── workflows/          # LangGraph workflow definitions
│   ├── retrievers/         # LangChain retriever implementations
│   └── lib/                # Shared utilities and types
├── docs/                   # Documentation and guides
├── infra/                  # Infrastructure as Code and deployment configs
├── tests/                  # End-to-end and integration tests
├── scripts/                # Development and deployment scripts
└── README.md              # Project overview and quick start
```

## 🎯 Apps Directory

### `/apps/web` - Frontend Application (Next.js 14)

**Purpose**: Modern React-based web application for real estate investment analysis and deal management.

**Key Features**:
- Deal discovery and mapping interface
- Property analysis and underwriting workbench
- Document intelligence viewer
- Investment committee memo builder
- Pipeline and task management

**Structure**:
```
apps/web/
├── src/
│   ├── app/               # Next.js 14 app directory (routing)
│   │   ├── (auth)/        # Authentication pages (login, signup)
│   │   ├── dashboard/     # Main dashboard and property views
│   │   ├── properties/    # Property detail and analysis pages
│   │   ├── underwriting/  # Underwriting workbench
│   │   ├── documents/     # Document intelligence interface
│   │   ├── memos/         # IC memo builder
│   │   ├── pipeline/      # Deal pipeline management
│   │   └── settings/      # User and organization settings
│   ├── components/        # React components
│   │   ├── ui/           # Base UI components (buttons, inputs, etc.)
│   │   ├── layout/       # Layout components (header, sidebar, footer)
│   │   ├── forms/        # Form components and validation
│   │   ├── maps/         # Map and geospatial components
│   │   ├── charts/       # Data visualization components
│   │   └── property/     # Property-specific components
│   ├── hooks/            # Custom React hooks
│   ├── lib/              # Utility functions and configurations
│   ├── stores/           # State management (Zustand stores)
│   ├── types/            # TypeScript type definitions
│   └── styles/           # Global styles and Tailwind config
├── public/               # Static assets
├── package.json          # Frontend dependencies
├── next.config.js        # Next.js configuration
├── tailwind.config.js    # Tailwind CSS configuration
└── tsconfig.json         # TypeScript configuration
```

### `/apps/api` - Backend Application (FastAPI)

**Purpose**: High-performance API server providing real estate investment analysis, AI-powered insights, and data management.

**Key Features**:
- Property search and filtering
- AI-powered valuation and comp analysis
- Document parsing and intelligence
- Underwriting calculations
- Geospatial analysis
- User authentication and authorization

**Structure**:
```
apps/api/
├── app/
│   ├── api/              # API route definitions
│   │   └── v1/          # API version 1
│   │       ├── auth.py  # Authentication endpoints
│   │       ├── properties.py  # Property management
│   │       ├── comps.py      # Comparable analysis
│   │       ├── underwriting.py # Financial modeling
│   │       ├── documents.py   # Document processing
│   │       ├── memos.py       # IC memo generation
│   │       └── pipeline.py    # Deal pipeline
│   ├── core/            # Core application logic
│   │   ├── config.py    # Configuration management
│   │   ├── database.py  # Database connection and models
│   │   ├── security.py  # Authentication and authorization
│   │   ├── logging.py   # Logging configuration
│   │   └── middleware.py # Custom middleware
│   ├── models/          # Database models (SQLAlchemy)
│   │   ├── user.py      # User and organization models
│   │   ├── property.py  # Property and listing models
│   │   ├── comp.py      # Comparable and valuation models
│   │   ├── underwriting.py # Financial analysis models
│   │   └── document.py  # Document and memo models
│   ├── services/        # Business logic services
│   │   ├── ai/          # AI and ML services
│   │   ├── geospatial/  # Map and location services
│   │   ├── mls/         # MLS/RESO integration
│   │   ├── storage/     # File storage services
│   │   └── email/       # Email and notification services
│   ├── schemas/         # Pydantic schemas for validation
│   └── utils/           # Utility functions
├── alembic/             # Database migrations
├── tests/               # Backend tests
├── requirements.txt     # Python dependencies
└── main.py             # Application entry point
```

## 📦 Packages Directory

### `/packages/ui` - Shared UI Components

**Purpose**: Reusable UI component library shared between frontend applications.

**Contents**:
- Button components with variants
- Form components and validation
- Data display components (tables, cards, lists)
- Navigation components
- Modal and overlay components
- Loading and error states
- Design system tokens

### `/packages/workflows` - LangGraph Workflows

**Purpose**: AI workflow definitions using LangGraph for deterministic real estate analysis pipelines.

**Contents**:
- Property analysis workflows
- Document processing workflows
- Underwriting calculation workflows
- IC memo generation workflows
- LOI generation workflows
- Error handling and retry logic

### `/packages/retrievers` - LangChain Retrievers

**Purpose**: Custom LangChain retrievers for real estate data and document search.

**Contents**:
- Property comp retrievers
- Document search retrievers
- Market data retrievers
- Geospatial data retrievers
- Hybrid search implementations

### `/packages/lib` - Shared Utilities

**Purpose**: Common utilities, types, and configurations shared across the monorepo.

**Contents**:
- TypeScript type definitions
- API client configurations
- Utility functions
- Constants and enums
- Validation schemas

## 📚 Documentation Directory

### `/docs`

**Purpose**: Comprehensive documentation for developers, users, and stakeholders.

**Contents**:
- `REPO_MAP.md` - This file (repository structure guide)
- `API_SPEC.md` - API documentation and specifications
- `CLAUDE.md` - AI collaboration guidelines and rules
- `PROMPT_DECLARATION.md` - Project requirements and specifications
- `DEPLOYMENT.md` - Deployment and infrastructure guides
- `CONTRIBUTING.md` - Development contribution guidelines

## 🏗️ Infrastructure Directory

### `/infra`

**Purpose**: Infrastructure as Code and deployment configurations.

**Contents**:
- Docker configurations
- Kubernetes manifests
- Terraform configurations
- CI/CD pipeline definitions
- Environment-specific configs
- Monitoring and logging setup

## 🧪 Testing Directory

### `/tests`

**Purpose**: End-to-end tests, integration tests, and test utilities.

**Contents**:
- E2E tests (Playwright)
- API integration tests
- Performance tests
- Test data and fixtures
- Test utilities and helpers

## 📜 Scripts Directory

### `/scripts`

**Purpose**: Development, deployment, and maintenance scripts.

**Contents**:
- Development setup scripts
- Database migration scripts
- Deployment scripts
- Monitoring and health check scripts
- Data import/export scripts

## 🔧 Configuration Files

### Root Level Configuration

- `package.json` - Monorepo configuration and scripts
- `.env.example` - Environment variable templates
- `.gitignore` - Git ignore patterns
- `docker-compose.yml` - Local development environment
- `README.md` - Project overview and quick start

### Frontend Configuration

- `apps/web/next.config.js` - Next.js configuration
- `apps/web/tailwind.config.js` - Tailwind CSS configuration
- `apps/web/tsconfig.json` - TypeScript configuration
- `apps/web/.eslintrc.js` - ESLint configuration

### Backend Configuration

- `apps/api/pyproject.toml` - Python project configuration
- `apps/api/alembic.ini` - Database migration configuration
- `apps/api/requirements.txt` - Python dependencies

## 🎯 Key Development Workflows

### Frontend Development
1. **Component Development**: Create reusable components in `/packages/ui`
2. **Page Development**: Build pages in `/apps/web/src/app`
3. **State Management**: Implement stores in `/apps/web/src/stores`
4. **API Integration**: Use API clients from `/packages/lib`

### Backend Development
1. **API Development**: Add endpoints in `/apps/api/app/api/v1`
2. **Model Development**: Create database models in `/apps/api/app/models`
3. **Service Development**: Implement business logic in `/apps/api/app/services`
4. **AI Integration**: Add workflows in `/packages/workflows`

### AI/ML Development
1. **Workflow Development**: Create LangGraph workflows in `/packages/workflows`
2. **Retriever Development**: Implement custom retrievers in `/packages/retrievers`
3. **Model Integration**: Connect AI services in `/apps/api/app/services/ai`

## 🚀 Deployment Architecture

### Frontend Deployment
- **Platform**: Vercel (with ISR and edge caching)
- **Build**: Next.js static generation and server-side rendering
- **CDN**: Global edge network for fast loading

### Backend Deployment
- **Platform**: Render (autoscaling)
- **Database**: PostgreSQL with pgvector extension
- **Cache**: Redis for sessions and job queues
- **Storage**: AWS S3 for file storage

### AI Services
- **Vector Database**: pgvector for embeddings
- **AI Models**: OpenAI GPT-4 and Anthropic Claude
- **Workflow Engine**: LangGraph for deterministic pipelines

## 📋 Development Guidelines

### Code Organization
- **Feature-based**: Organize code by business features
- **Layer separation**: Clear separation between UI, API, and data layers
- **Shared code**: Extract common functionality to packages
- **Type safety**: Use TypeScript throughout the frontend

### Testing Strategy
- **Unit tests**: Test individual components and functions
- **Integration tests**: Test API endpoints and database operations
- **E2E tests**: Test complete user workflows
- **Performance tests**: Monitor API response times and frontend performance

### Documentation Standards
- **Code comments**: Explain complex business logic
- **API documentation**: Auto-generated OpenAPI specs
- **Component documentation**: Storybook for UI components
- **Architecture documentation**: Keep this repo map updated

This repository structure is designed to support a scalable, maintainable, and high-performance real estate investment platform with AI-powered insights and analysis capabilities.
