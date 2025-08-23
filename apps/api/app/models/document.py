"""
YieldScout AI - Document Database Model
Document intelligence and processing for real estate analysis
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB, ARRAY
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class DocumentType(str, enum.Enum):
    """Document types for real estate analysis."""
    T12 = "t12"  # Trailing 12 months
    RENT_ROLL = "rent_roll"
    OM = "om"  # Offering Memorandum
    INSPECTION = "inspection"
    APPRAISAL = "appraisal"
    SURVEY = "survey"
    TITLE = "title"
    LEASE = "lease"
    CONTRACT = "contract"
    FINANCIAL = "financial"
    MARKET_REPORT = "market_report"
    OTHER = "other"

class DocumentStatus(str, enum.Enum):
    """Document processing status."""
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    PROCESSED = "processed"
    FAILED = "failed"
    EXPIRED = "expired"

class Document(Base):
    """
    Document model for real estate document intelligence.
    
    Stores documents like T12, rent rolls, OMs, inspection reports
    with vector embeddings for AI analysis and RAG.
    """
    
    # Property relationship
    property_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the property this document relates to"
    )
    
    # Document metadata
    document_type = Column(
        Enum(DocumentType),
        nullable=False,
        comment="Type of document"
    )
    
    title = Column(
        String(255),
        nullable=False,
        comment="Document title"
    )
    
    description = Column(
        Text,
        nullable=True,
        comment="Document description"
    )
    
    filename = Column(
        String(255),
        nullable=False,
        comment="Original filename"
    )
    
    file_size = Column(
        Integer,
        nullable=True,
        comment="File size in bytes"
    )
    
    mime_type = Column(
        String(100),
        nullable=True,
        comment="MIME type of the document"
    )
    
    # Storage and access
    url = Column(
        String(500),
        nullable=False,
        comment="URL to access the document"
    )
    
    storage_path = Column(
        String(500),
        nullable=True,
        comment="Storage path in cloud storage"
    )
    
    bucket_name = Column(
        String(100),
        nullable=True,
        comment="Cloud storage bucket name"
    )
    
    # Vector embeddings for AI
    vector = Column(
        ARRAY(Float),
        nullable=True,
        comment="Document vector embedding"
    )
    
    embedding_model = Column(
        String(50),
        nullable=True,
        comment="Model used for embeddings"
    )
    
    # Processing status
    status = Column(
        Enum(DocumentStatus),
        default=DocumentStatus.UPLOADED,
        nullable=False,
        comment="Document processing status"
    )
    
    # Extracted data
    extracted_text = Column(
        Text,
        nullable=True,
        comment="Extracted text content"
    )
    
    structured_data = Column(
        JSONB,
        nullable=True,
        comment="Structured data extracted from document"
    )
    
    # T12 specific data
    t12_data = Column(
        JSONB,
        nullable=True,
        comment="T12 financial data"
    )
    
    # Rent roll specific data
    rent_roll_data = Column(
        JSONB,
        nullable=True,
        comment="Rent roll data"
    )
    
    # OM specific data
    om_data = Column(
        JSONB,
        nullable=True,
        comment="Offering memorandum data"
    )
    
    # Inspection specific data
    inspection_data = Column(
        JSONB,
        nullable=True,
        comment="Inspection report data"
    )
    
    # AI analysis results
    ai_analysis = Column(
        JSONB,
        nullable=True,
        comment="AI analysis of document content"
    )
    
    # KPIs and metrics
    kpis = Column(
        JSONB,
        nullable=True,
        comment="Key performance indicators extracted"
    )
    
    anomalies = Column(
        JSONB,
        nullable=True,
        comment="Anomalies detected in document"
    )
    
    # Citations and evidence
    citations = Column(
        JSONB,
        nullable=True,
        comment="Citations and evidence from document"
    )
    
    # Processing metadata
    processing_started_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When processing started"
    )
    
    processing_completed_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When processing completed"
    )
    
    processing_duration = Column(
        Float,
        nullable=True,
        comment="Processing duration in seconds"
    )
    
    # Quality metrics
    data_quality_score = Column(
        Float,
        nullable=True,
        comment="Data quality score (0-100)"
    )
    
    confidence_score = Column(
        Float,
        nullable=True,
        comment="Confidence in extracted data (0-100)"
    )
    
    # Security and access
    is_public = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether document is publicly accessible"
    )
    
    access_level = Column(
        String(50),
        default="private",
        nullable=False,
        comment="Access level for the document"
    )
    
    # Relationships
    property = relationship("Property", back_populates="documents")
    
    def __init__(self, **kwargs):
        """Initialize document with default values."""
        super().__init__(**kwargs)
    
    @property
    def file_extension(self) -> str:
        """Get file extension."""
        if self.filename:
            return self.filename.split('.')[-1].lower()
        return ""
    
    @property
    def is_image(self) -> bool:
        """Check if document is an image."""
        image_types = ['jpg', 'jpeg', 'png', 'gif', 'bmp', 'tiff', 'webp']
        return self.file_extension in image_types
    
    @property
    def is_pdf(self) -> bool:
        """Check if document is a PDF."""
        return self.file_extension == 'pdf'
    
    @property
    def is_processed(self) -> bool:
        """Check if document is processed."""
        return self.status == DocumentStatus.PROCESSED
    
    @property
    def processing_time(self) -> Optional[float]:
        """Get processing time in seconds."""
        if self.processing_started_at and self.processing_completed_at:
            return (self.processing_completed_at - self.processing_started_at).total_seconds()
        return None
    
    def extract_t12_data(self) -> dict:
        """Extract T12 financial data from document."""
        if self.document_type != DocumentType.T12:
            return {}
        
        # This would use AI to extract T12 data
        # For now, return structured format
        return {
            "gross_revenue": None,
            "operating_expenses": None,
            "net_operating_income": None,
            "vacancy_rate": None,
            "expense_ratio": None,
            "period": None
        }
    
    def extract_rent_roll_data(self) -> dict:
        """Extract rent roll data from document."""
        if self.document_type != DocumentType.RENT_ROLL:
            return {}
        
        # This would use AI to extract rent roll data
        return {
            "units": [],
            "total_units": 0,
            "total_rent": 0,
            "vacancy_rate": 0,
            "average_rent": 0
        }
    
    def extract_om_data(self) -> dict:
        """Extract offering memorandum data from document."""
        if self.document_type != DocumentType.OM:
            return {}
        
        # This would use AI to extract OM data
        return {
            "property_overview": None,
            "financial_summary": None,
            "market_analysis": None,
            "investment_highlights": None
        }
    
    def extract_inspection_data(self) -> dict:
        """Extract inspection report data from document."""
        if self.document_type != DocumentType.INSPECTION:
            return {}
        
        # This would use AI to extract inspection data
        return {
            "overall_condition": None,
            "major_issues": [],
            "minor_issues": [],
            "estimated_repair_costs": None,
            "recommendations": []
        }
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert document to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['file_extension'] = self.file_extension
        data['is_image'] = self.is_image
        data['is_pdf'] = self.is_pdf
        data['is_processed'] = self.is_processed
        data['processing_time'] = self.processing_time
        
        return data
    
    def __repr__(self) -> str:
        """String representation of document."""
        return f"<Document(id={self.id}, type='{self.document_type}', title='{self.title}')>"
