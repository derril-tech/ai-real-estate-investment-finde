# YieldScout AI - Real Estate Investment Finder

> Find, underwrite, and close high alpha deals—faster and with evidence.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Node.js](https://img.shields.io/badge/Node.js-18+-green.svg)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14+-black.svg)](https://nextjs.org/)

## 🚀 Overview

YieldScout AI is an AI native investment discovery and underwriting platform for residential and commercial real estate. It orchestrates deal sourcing → comp selection → underwriting → IC memo → LOI with explainable RAG, deterministic workflows, and geospatial intelligence.

### Key Features

- **Multi-Source Deal Sourcing**: MLS/RESO integration, brokerage feeds, off-market uploads
- **AI-Powered Valuation**: Hybrid AVM with comp RAG, confidence bands, and adjustments
- **Underwriting Workbench**: Cap rate, DSCR, IRR, cash-on-cash calculations with scenario analysis
- **Document Intelligence**: Parse T12, rent rolls, OMs with line-level citations
- **Geospatial Analysis**: Market intelligence with risk layers and demographic data
- **IC Memo Generation**: Automated investment committee memos with citations
- **Pipeline Management**: Deal tracking and workflow automation

## 🏗️ Architecture

```
yieldscout-ai/
├── apps/
│   ├── web/          # Next.js 14 frontend
│   └── api/          # FastAPI backend
├── packages/
│   ├── ui/           # Shared UI components
│   ├── workflows/    # LangGraph workflows
│   ├── retrievers/   # LangChain retrievers
│   └── lib/          # Shared utilities
├── docs/             # Documentation
├── infra/            # Infrastructure configs
└── tests/            # E2E and integration tests
```

### Tech Stack

**Frontend:**
- Next.js 14 (App Router)
- React 18 + TypeScript
- Tailwind CSS
- Zustand (state management)
- React Query (server state)
- Mapbox GL JS (mapping)

**Backend:**
- FastAPI (Python 3.11+)
- SQLAlchemy 2.0 (async)
- PostgreSQL + pgvector
- Redis (caching/queues)
- LangGraph (AI workflows)
- LangChain (RAG)

**AI/ML:**
- OpenAI GPT-4
- Anthropic Claude
- Custom embeddings
- Vector similarity search

## 🚀 Quick Start

### Prerequisites

- **Node.js 18+**
- **Python 3.11+**
- **PostgreSQL 14+** (with pgvector extension)
- **Redis 6+**

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-org/yieldscout-ai.git
   cd yieldscout-ai
   ```

2. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

3. **Install dependencies**
   ```bash
   # Install Node.js dependencies
   npm install
   
   # Install Python dependencies
   cd apps/api
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cd ../..
   ```

4. **Set up database**
   ```bash
   # Create PostgreSQL database
   createdb yieldscout_ai
   
   # Run migrations
   cd apps/api
   source venv/bin/activate
   alembic upgrade head
   cd ../..
   ```

5. **Start development servers**

   **Windows:**
   ```powershell
   .\scripts\dev.ps1
   ```

   **macOS/Linux:**
   ```bash
   ./scripts/dev.sh
   ```

   **Manual:**
   ```bash
   # Terminal 1: Backend
   cd apps/api
   source venv/bin/activate
   uvicorn app.main:app --reload --port 8000
   
   # Terminal 2: Frontend
   npm run dev:web
   ```

6. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## 📚 Documentation

- **[Repository Map](docs/REPO_MAP.md)** - Complete project structure guide
- **[API Specification](docs/API_SPEC.md)** - Comprehensive API documentation
- **[Claude Guidelines](docs/CLAUDE.md)** - AI collaboration guidelines
- **[Project Brief](PROJECT_BRIEF.md)** - Detailed project requirements

## 🛠️ Development

### Project Structure

```
apps/web/src/
├── app/              # Next.js app directory (routing)
├── components/       # React components
├── hooks/           # Custom React hooks
├── lib/             # Utilities and configurations
├── stores/          # Zustand state stores
└── types/           # TypeScript type definitions

apps/api/app/
├── api/             # API route definitions
├── core/            # Core application logic
├── models/          # Database models
├── services/        # Business logic services
├── schemas/         # Pydantic schemas
└── utils/           # Utility functions
```

### Available Scripts

```bash
# Development
npm run dev          # Start both frontend and backend
npm run dev:web      # Start frontend only
npm run dev:api      # Start backend only

# Building
npm run build        # Build all packages
npm run build:web    # Build frontend
npm run build:api    # Build backend

# Testing
npm run test         # Run all tests
npm run test:web     # Run frontend tests
npm run test:api     # Run backend tests
npm run test:e2e     # Run end-to-end tests

# Linting and Formatting
npm run lint         # Lint all code
npm run format       # Format all code
npm run type-check   # TypeScript type checking
```

### Database Migrations

```bash
cd apps/api
source venv/bin/activate

# Create new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

### Environment Variables

Key environment variables to configure:

```bash
# Required
DATABASE_URL=postgresql://user:pass@localhost:5432/yieldscout_ai
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
MAPBOX_ACCESS_TOKEN=your-mapbox-token
GOOGLE_MAPS_API_KEY=your-google-maps-key

# Optional
STORAGE_BUCKET=your-s3-bucket
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
```

## 🧪 Testing

### Running Tests

```bash
# Unit tests
npm run test

# Integration tests
npm run test:integration

# End-to-end tests
npm run test:e2e

# Test coverage
npm run test:coverage
```

### Test Structure

```
tests/
├── unit/            # Unit tests
├── integration/     # Integration tests
├── e2e/            # End-to-end tests
└── fixtures/       # Test data and fixtures
```

## 🚀 Deployment

### Production Deployment

1. **Frontend (Vercel)**
   ```bash
   npm run build:web
   # Deploy to Vercel
   ```

2. **Backend (Render)**
   ```bash
   npm run build:api
   # Deploy to Render
   ```

3. **Database (PostgreSQL)**
   - Set up managed PostgreSQL with pgvector
   - Configure connection pooling
   - Set up automated backups

4. **Infrastructure**
   - Redis for caching and queues
   - S3 for file storage
   - CDN for static assets

### Environment Configuration

```bash
# Production environment variables
ENVIRONMENT=production
DEBUG=false
DATABASE_URL=your-production-db-url
REDIS_URL=your-production-redis-url
# ... other production settings
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow the existing code style and conventions
- Write tests for new features
- Update documentation as needed
- Ensure all tests pass before submitting PR

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check the [docs](docs/) directory
- **Issues**: [GitHub Issues](https://github.com/your-org/yieldscout-ai/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/yieldscout-ai/discussions)
- **Email**: support@yieldscout.ai

## 🙏 Acknowledgments

- Built with [Next.js](https://nextjs.org/) and [FastAPI](https://fastapi.tiangolo.com/)
- AI powered by [OpenAI](https://openai.com/) and [Anthropic](https://anthropic.com/)
- Maps by [Mapbox](https://mapbox.com/)
- Icons by [Heroicons](https://heroicons.com/)

---

**YieldScout AI** - Transforming real estate investment with AI-powered insights.
