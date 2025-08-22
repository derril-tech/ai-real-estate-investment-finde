# Database Models Directory Instructions

This directory contains SQLAlchemy database models for the YieldScout AI backend application.

## 📁 Directory Structure

```
models/
├── __init__.py          # Model imports and database setup
├── base.py             # Base model class with common fields
├── user.py             # User and organization models
├── property.py         # Property and listing models
├── comp.py             # Comparable and valuation models
├── underwriting.py     # Financial analysis models
├── document.py         # Document and memo models
├── pipeline.py         # Deal pipeline models
└── analytics.py        # Analytics and reporting models
```

## 🎯 Model Guidelines

### 1. Base Model (`base.py`)
**Purpose**: Common fields and functionality shared across all models.

**TODO: Create base model with:**
- [ ] UUID primary key generation
- [ ] Created/updated timestamps
- [ ] Soft delete functionality
- [ ] Audit trail fields
- [ ] Common query methods
- [ ] JSON serialization helpers

**Requirements:**
- Use UUID4 for primary keys
- Include created_at and updated_at timestamps
- Support soft deletes with deleted_at field
- Include audit fields (created_by, updated_by)
- Provide JSON serialization methods

### 2. User Models (`user.py`)
**Purpose**: User authentication, authorization, and organization management.

**TODO: Create these models:**
- [ ] User (authentication, profile, preferences)
- [ ] Organization (company, team management)
- [ ] Role (permissions, access control)
- [ ] Team (user groups within organizations)
- [ ] UserSession (login sessions, tokens)
- [ ] UserPreference (user settings, defaults)

**Key Fields:**
- User: id, email, password_hash, name, role_id, organization_id, is_active, last_login
- Organization: id, name, subscription_plan, settings, created_at
- Role: id, name, permissions, organization_id
- Team: id, name, organization_id, members (many-to-many)

### 3. Property Models (`property.py`)
**Purpose**: Property listings, details, and market data.

**TODO: Create these models:**
- [ ] Property (core property information)
- [ ] PropertyImage (property photos and media)
- [ ] PropertyFeature (amenities, characteristics)
- [ ] PropertyHistory (price changes, status updates)
- [ ] MarketData (market statistics and trends)
- [ ] PropertyNote (user notes and annotations)

**Key Fields:**
- Property: id, address, coordinates, property_type, listing_price, sqft, beds, baths, year_built, lot_size, status, source, organization_id
- PropertyImage: id, property_id, url, caption, order, is_primary
- PropertyFeature: id, property_id, feature_type, value, description
- PropertyHistory: id, property_id, field_name, old_value, new_value, changed_at, changed_by

### 4. Comparable Models (`comp.py`)
**Purpose**: Comparable property analysis and valuation data.

**TODO: Create these models:**
- [ ] Comparable (comparable property data)
- [ ] CompAnalysis (analysis results and adjustments)
- [ ] Valuation (AVM results and confidence scores)
- [ ] MarketComp (market-level comparable data)
- [ ] CompAdjustment (adjustment factors and calculations)

**Key Fields:**
- Comparable: id, subject_property_id, comp_property_id, distance_miles, similarity_score, sale_date, sale_price
- CompAnalysis: id, property_id, analysis_type, estimated_value, confidence_score, comps_used, adjustments_json
- Valuation: id, property_id, avm_price, confidence_band_low, confidence_band_high, method, model_version

### 5. Underwriting Models (`underwriting.py`)
**Purpose**: Financial analysis and underwriting calculations.

**TODO: Create these models:**
- [ ] Underwriting (main underwriting record)
- [ ] UnderwritingInput (input parameters and assumptions)
- [ ] UnderwritingOutput (calculated results and metrics)
- [ ] UnderwritingScenario (multiple scenario analysis)
- [ ] CashFlow (monthly and annual cash flow projections)
- [ ] SensitivityAnalysis (sensitivity analysis results)

**Key Fields:**
- Underwriting: id, property_id, user_id, status, created_at, updated_at
- UnderwritingInput: id, underwriting_id, purchase_price, down_payment_percent, interest_rate, loan_term, monthly_rent, expenses_json
- UnderwritingOutput: id, underwriting_id, dscr, cash_on_cash, irr, cap_rate, break_even_ratio, payback_period
- UnderwritingScenario: id, underwriting_id, name, inputs_json, outputs_json, is_base_case

### 6. Document Models (`document.py`)
**Purpose**: Document processing and AI analysis results.

**TODO: Create these models:**
- [ ] Document (uploaded document metadata)
- [ ] DocumentAnalysis (AI analysis results)
- [ ] DocumentExtraction (extracted data and KPIs)
- [ ] Memo (investment committee memos)
- [ ] MemoSection (memo content sections)
- [ ] LOI (letter of intent documents)

**Key Fields:**
- Document: id, filename, file_url, document_type, property_id, user_id, status, file_size, pages, uploaded_at
- DocumentAnalysis: id, document_id, analysis_type, confidence_score, extracted_data_json, anomalies_json, citations_json
- Memo: id, property_id, user_id, template, status, generated_at, pdf_url, word_count

### 7. Pipeline Models (`pipeline.py`)
**Purpose**: Deal pipeline management and workflow tracking.

**TODO: Create these models:**
- [ ] Pipeline (deal pipeline stages)
- [ ] PipelineStage (individual pipeline stages)
- [ ] PipelineNote (notes and comments)
- [ ] PipelineTask (tasks and to-dos)
- [ ] PipelineAlert (alerts and notifications)
- [ ] PipelineHistory (stage transitions and history)

**Key Fields:**
- Pipeline: id, name, organization_id, stages_json, created_at
- PipelineStage: id, pipeline_id, property_id, stage_name, status, added_at, moved_at, notes
- PipelineTask: id, pipeline_stage_id, title, description, assigned_to, due_date, status, priority

### 8. Analytics Models (`analytics.py`)
**Purpose**: Analytics data and reporting.

**TODO: Create these models:**
- [ ] MarketAnalytics (market-level analytics)
- [ ] PortfolioAnalytics (portfolio performance)
- [ ] UserAnalytics (user behavior and usage)
- [ ] PerformanceMetrics (system performance data)
- [ ] Report (generated reports and exports)

## 🛠️ Development Guidelines

### Model Structure
```python
from sqlalchemy import Column, String, Integer, Float, DateTime, Boolean, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from app.models.base import BaseModel
import uuid

class ExampleModel(BaseModel):
    __tablename__ = "examples"
    
    # Primary key
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Foreign keys
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    
    # Core fields
    name = Column(String(255), nullable=False)
    description = Column(String(1000))
    status = Column(String(50), default="active")
    
    # Numeric fields
    price = Column(Float)
    quantity = Column(Integer, default=1)
    
    # JSON fields for flexible data
    metadata = Column(JSON)
    settings = Column(JSON, default={})
    
    # Relationships
    user = relationship("User", back_populates="examples")
    organization = relationship("Organization", back_populates="examples")
    
    # Indexes
    __table_args__ = (
        Index('idx_example_user_id', 'user_id'),
        Index('idx_example_status', 'status'),
        Index('idx_example_created_at', 'created_at'),
    )
```

### Database Design Principles

1. **Normalization**: Follow 3NF where possible, but denormalize for performance when needed
2. **Indexing**: Create indexes on frequently queried fields
3. **Constraints**: Use database constraints for data integrity
4. **Relationships**: Define clear foreign key relationships
5. **Audit Trail**: Track changes and maintain history
6. **Soft Deletes**: Use soft deletes instead of hard deletes
7. **JSON Fields**: Use JSON fields for flexible, schema-less data

### Field Types and Constraints

```python
# Common field patterns
id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
created_at = Column(DateTime(timezone=True), server_default=func.now())
updated_at = Column(DateTime(timezone=True), onupdate=func.now())
deleted_at = Column(DateTime(timezone=True), nullable=True)

# String fields with constraints
name = Column(String(255), nullable=False)
email = Column(String(255), unique=True, nullable=False)
status = Column(String(50), default="active")

# Numeric fields
price = Column(Numeric(10, 2), nullable=False)
percentage = Column(Float, default=0.0)

# JSON fields
metadata = Column(JSON, default={})
settings = Column(JSON, default={})

# Boolean fields
is_active = Column(Boolean, default=True)
is_primary = Column(Boolean, default=False)
```

### Relationships

```python
# One-to-Many
class User(BaseModel):
    properties = relationship("Property", back_populates="user")

class Property(BaseModel):
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    user = relationship("User", back_populates="properties")

# Many-to-Many
class Property(BaseModel):
    features = relationship("PropertyFeature", secondary="property_feature_association")

class Feature(BaseModel):
    properties = relationship("Property", secondary="property_feature_association")

# Association table
property_feature_association = Table(
    "property_feature_association",
    Base.metadata,
    Column("property_id", UUID(as_uuid=True), ForeignKey("properties.id")),
    Column("feature_id", UUID(as_uuid=True), ForeignKey("features.id"))
)
```

### Validation and Constraints

```python
from sqlalchemy import CheckConstraint

class Property(BaseModel):
    __tablename__ = "properties"
    
    # Field constraints
    listing_price = Column(Numeric(10, 2), CheckConstraint("listing_price > 0"))
    sqft = Column(Integer, CheckConstraint("sqft > 0"))
    beds = Column(Integer, CheckConstraint("beds >= 0"))
    baths = Column(Float, CheckConstraint("baths >= 0"))
    
    # Status validation
    status = Column(String(50), CheckConstraint("status IN ('active', 'pending', 'sold', 'withdrawn')"))
```

### Migration Strategy

1. **Version Control**: All schema changes go through migrations
2. **Backward Compatibility**: Maintain backward compatibility when possible
3. **Data Migration**: Include data migration scripts in migrations
4. **Testing**: Test migrations on staging before production
5. **Rollback**: Ensure migrations can be rolled back

### Performance Considerations

1. **Indexing**: Create indexes on frequently queried fields
2. **Partitioning**: Consider table partitioning for large tables
3. **Archiving**: Archive old data to maintain performance
4. **Caching**: Use Redis for frequently accessed data
5. **Query Optimization**: Write efficient queries and use query optimization

## 📋 Model Checklist

Before creating any model, ensure:

- [ ] Table name follows naming convention
- [ ] Primary key is UUID4
- [ ] Timestamps included (created_at, updated_at)
- [ ] Soft delete support (deleted_at)
- [ ] Audit fields included (created_by, updated_by)
- [ ] Foreign key relationships defined
- [ ] Indexes created for performance
- [ ] Constraints added for data integrity
- [ ] JSON fields for flexible data
- [ ] Relationships properly defined
- [ ] Migration script created
- [ ] Tests written for model
- [ ] Documentation updated

## 🔗 Integration Points

### API Integration
- Models should support JSON serialization
- Include validation schemas (Pydantic)
- Support filtering and pagination
- Handle relationships in API responses

### Authentication & Authorization
- Include user and organization context
- Support row-level security
- Track audit trails
- Handle permissions and roles

### AI Integration
- Store AI analysis results
- Track model versions and confidence scores
- Support document processing results
- Handle workflow state management

This directory is the foundation of the data layer. All models should be designed for scalability, performance, and maintainability.
