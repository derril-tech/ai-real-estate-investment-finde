# YieldScout AI Backend API

FastAPI backend application for the AI native investment discovery and underwriting platform.

## Tech Stack

- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens
- **Documentation**: OpenAPI/Swagger
- **Testing**: pytest
- **Migrations**: Alembic
- **Logging**: Structured logging with structlog

## Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Redis (optional, for caching)

### Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp ../../env.example .env
```

### Database Setup

```bash
# Create database
createdb yieldscout

# Run migrations
alembic upgrade head

# Seed database (optional)
python -m app.scripts.seed_data
```

### Development

```bash
# Start development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
pytest

# Run tests with coverage
pytest --cov=app --cov-report=html

# Run linting
flake8 app/

# Run type checking
mypy app/

# Run migrations
alembic revision --autogenerate -m "Description"
alembic upgrade head
```

### Environment Variables

Create a `.env` file with the following variables:

```env
# Database
DATABASE_URL=postgresql://yieldscout:yieldscout123@localhost:5432/yieldscout

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API Configuration
ENVIRONMENT=development
DEBUG=true
ALLOWED_ORIGINS=["http://localhost:3000"]

# External Services
OPENAI_API_KEY=your-openai-api-key
REDIS_URL=redis://localhost:6379
```

## Project Structure

```
app/
├── api/                    # API routes and endpoints
│   └── v1/                # API version 1
│       ├── api.py         # Main router
│       ├── properties.py  # Property endpoints
│       └── underwriting.py # Underwriting endpoints
├── core/                  # Core configuration
│   ├── config.py          # Settings and configuration
│   ├── database.py        # Database connection and models
│   ├── logging.py         # Logging configuration
│   └── middleware.py      # Custom middleware
├── models/                # SQLAlchemy models
│   ├── base.py           # Base model
│   ├── property.py       # Property model
│   └── user.py           # User model
├── schemas/               # Pydantic schemas
│   ├── property.py       # Property schemas
│   └── underwriting.py   # Underwriting schemas
├── services/              # Business logic
│   ├── property.py       # Property service
│   └── underwriting.py   # Underwriting service
└── main.py               # FastAPI application
```

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## Key Features

- **RESTful API**: Standard REST endpoints with proper HTTP methods
- **Authentication**: JWT-based authentication and authorization
- **Validation**: Request/response validation with Pydantic
- **Database**: PostgreSQL with SQLAlchemy ORM and Alembic migrations
- **Logging**: Structured logging for monitoring and debugging
- **Rate Limiting**: Built-in rate limiting middleware
- **CORS**: Cross-origin resource sharing configuration
- **Health Checks**: Health check endpoints for monitoring

## Development Guidelines

### Adding New Endpoints

```python
# api/v1/properties.py
from fastapi import APIRouter, Depends, HTTPException
from app.schemas.property import PropertyCreate, PropertyResponse
from app.services.property import PropertyService

router = APIRouter()

@router.post("/", response_model=PropertyResponse)
async def create_property(
    property_data: PropertyCreate,
    service: PropertyService = Depends()
):
    return await service.create_property(property_data)
```

### Database Models

```python
# models/property.py
from sqlalchemy import Column, String, Integer, Float, DateTime
from app.models.base import Base

class Property(Base):
    __tablename__ = "properties"
    
    id = Column(String, primary_key=True)
    address = Column(String, nullable=False)
    listing_price = Column(Float, nullable=False)
    # ... other fields
```

### Pydantic Schemas

```python
# schemas/property.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class PropertyCreate(BaseModel):
    address: str = Field(..., description="Property address")
    listing_price: float = Field(..., gt=0, description="Listing price")
    
class PropertyResponse(BaseModel):
    id: str
    address: str
    listing_price: float
    created_at: datetime
    
    class Config:
        from_attributes = True
```

## Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_properties.py

# Run tests with verbose output
pytest -v

# Run tests and generate coverage report
pytest --cov=app --cov-report=html
```

## Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "Add new field"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# Show migration history
alembic history
```

## Deployment

### Docker

```bash
# Build image
docker build -f Dockerfile.api -t yieldscout-api .

# Run container
docker run -p 8000:8000 yieldscout-api
```

### Production

1. Set `ENVIRONMENT=production`
2. Configure production database
3. Set up reverse proxy (nginx)
4. Use process manager (systemd, supervisor)
5. Configure monitoring and logging

## Monitoring

- **Health Check**: `GET /health`
- **Metrics**: Prometheus metrics endpoint
- **Logging**: Structured JSON logs
- **Error Tracking**: Sentry integration

## Troubleshooting

### Common Issues

1. **Database connection errors**: Check DATABASE_URL and PostgreSQL service
2. **Import errors**: Ensure virtual environment is activated
3. **Migration errors**: Check Alembic configuration and database state

### Getting Help

- Check the [FastAPI documentation](https://fastapi.tiangolo.com/)
- Review the [SQLAlchemy documentation](https://docs.sqlalchemy.org/)
- Open an issue in the repository
