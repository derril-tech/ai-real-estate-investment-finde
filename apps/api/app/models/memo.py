"""
YieldScout AI - Investment Committee Memo Database Model
IC memo generation and management
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class MemoStatus(str, enum.Enum):
    """Memo status."""
    DRAFT = "draft"
    IN_REVIEW = "in_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    PUBLISHED = "published"

class MemoSection(str, enum.Enum):
    """Memo sections."""
    EXECUTIVE_SUMMARY = "executive_summary"
    PROPERTY_OVERVIEW = "property_overview"
    MARKET_ANALYSIS = "market_analysis"
    FINANCIAL_ANALYSIS = "financial_analysis"
    COMPARABLE_ANALYSIS = "comparable_analysis"
    RISK_ASSESSMENT = "risk_assessment"
    RECOMMENDATION = "recommendation"
    APPENDICES = "appendices"

class Memo(Base):
    """
    Investment Committee Memo model.
    
    Stores generated IC memos with sections, citations,
    and supporting data for investment decisions.
    """
    
    # Property relationship
    property_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the property this memo is for"
    )
    
    # Memo metadata
    title = Column(
        String(255),
        nullable=False,
        comment="Memo title"
    )
    
    version = Column(
        Integer,
        default=1,
        nullable=False,
        comment="Memo version number"
    )
    
    status = Column(
        Enum(MemoStatus),
        default=MemoStatus.DRAFT,
        nullable=False,
        comment="Memo status"
    )
    
    # Memo content
    sections_json = Column(
        JSONB,
        nullable=False,
        comment="Memo sections and content"
    )
    
    # Executive summary
    executive_summary = Column(
        Text,
        nullable=True,
        comment="Executive summary"
    )
    
    # Investment thesis
    investment_thesis = Column(
        Text,
        nullable=True,
        comment="Investment thesis"
    )
    
    # Key metrics
    key_metrics = Column(
        JSONB,
        nullable=True,
        comment="Key investment metrics"
    )
    
    # Risk assessment
    risk_assessment = Column(
        JSONB,
        nullable=True,
        comment="Risk assessment and mitigation"
    )
    
    # Recommendation
    recommendation = Column(
        String(50),
        nullable=True,
        comment="Investment recommendation"
    )
    
    # Citations and evidence
    citations_json = Column(
        JSONB,
        nullable=True,
        comment="Citations and evidence"
    )
    
    # Supporting data
    supporting_data = Column(
        JSONB,
        nullable=True,
        comment="Supporting data and charts"
    )
    
    # PDF export
    pdf_url = Column(
        String(500),
        nullable=True,
        comment="URL to PDF version"
    )
    
    pdf_generated_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When PDF was generated"
    )
    
    # AI generation
    ai_generated = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether memo was AI generated"
    )
    
    ai_model_version = Column(
        String(50),
        nullable=True,
        comment="AI model version used"
    )
    
    # Review and approval
    reviewed_by = Column(
        UUID(as_uuid=True),
        nullable=True,
        comment="User who reviewed this memo"
    )
    
    reviewed_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When memo was reviewed"
    )
    
    review_notes = Column(
        Text,
        nullable=True,
        comment="Review notes and comments"
    )
    
    approved_by = Column(
        UUID(as_uuid=True),
        nullable=True,
        comment="User who approved this memo"
    )
    
    approved_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When memo was approved"
    )
    
    # Metadata
    is_template = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether this is a template"
    )
    
    template_name = Column(
        String(100),
        nullable=True,
        comment="Template name if this is a template"
    )
    
    # Relationships
    property = relationship("Property", back_populates="memos")
    
    def __init__(self, **kwargs):
        """Initialize memo with default values."""
        super().__init__(**kwargs)
        if not self.sections_json:
            self.sections_json = {}
    
    @property
    def is_approved(self) -> bool:
        """Check if memo is approved."""
        return self.status == MemoStatus.APPROVED
    
    @property
    def is_published(self) -> bool:
        """Check if memo is published."""
        return self.status == MemoStatus.PUBLISHED
    
    @property
    def has_pdf(self) -> bool:
        """Check if memo has PDF version."""
        return bool(self.pdf_url)
    
    def get_section_content(self, section: MemoSection) -> Optional[str]:
        """Get content for a specific section."""
        return self.sections_json.get(section.value, {}).get('content')
    
    def set_section_content(self, section: MemoSection, content: str) -> None:
        """Set content for a specific section."""
        if section.value not in self.sections_json:
            self.sections_json[section.value] = {}
        self.sections_json[section.value]['content'] = content
        self.sections_json[section.value]['updated_at'] = datetime.utcnow().isoformat()
    
    def add_citation(self, section: str, citation: dict) -> None:
        """Add a citation to the memo."""
        if not self.citations_json:
            self.citations_json = {}
        if section not in self.citations_json:
            self.citations_json[section] = []
        self.citations_json[section].append(citation)
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert memo to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['is_approved'] = self.is_approved
        data['is_published'] = self.is_published
        data['has_pdf'] = self.has_pdf
        
        return data
    
    def __repr__(self) -> str:
        """String representation of memo."""
        return f"<Memo(id={self.id}, title='{self.title}', status='{self.status}')>"
