"""
YieldScout AI - Scenario Database Model
Multiple underwriting scenarios and sensitivity analysis
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class ScenarioType(str, enum.Enum):
    """Types of underwriting scenarios."""
    BASE = "base"
    OPTIMISTIC = "optimistic"
    PESSIMISTIC = "pessimistic"
    SENSITIVITY = "sensitivity"
    STRESS_TEST = "stress_test"
    CUSTOM = "custom"

class Scenario(Base):
    """
    Scenario model for multiple underwriting scenarios.
    
    Stores different underwriting scenarios for comparison,
    sensitivity analysis, and stress testing.
    """
    
    # Underwriting relationship
    underwrite_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the parent underwriting"
    )
    
    # Scenario metadata
    name = Column(
        String(255),
        nullable=False,
        comment="Scenario name"
    )
    
    scenario_type = Column(
        Enum(ScenarioType),
        nullable=False,
        comment="Type of scenario"
    )
    
    description = Column(
        Text,
        nullable=True,
        comment="Scenario description"
    )
    
    # Scenario parameters
    params_json = Column(
        JSONB,
        nullable=False,
        comment="Scenario parameters and assumptions"
    )
    
    # Calculated metrics
    metrics_json = Column(
        JSONB,
        nullable=True,
        comment="Calculated financial metrics"
    )
    
    # Key metrics (for easy querying)
    cash_flow = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Monthly cash flow"
    )
    
    cash_on_cash_return = Column(
        Float,
        nullable=True,
        comment="Cash on cash return (percentage)"
    )
    
    cap_rate = Column(
        Float,
        nullable=True,
        comment="Capitalization rate (percentage)"
    )
    
    internal_rate_of_return = Column(
        Float,
        nullable=True,
        comment="Internal rate of return (percentage)"
    )
    
    debt_service_coverage_ratio = Column(
        Float,
        nullable=True,
        comment="Debt service coverage ratio"
    )
    
    # Risk metrics
    risk_score = Column(
        Float,
        nullable=True,
        comment="Risk score (0-100)"
    )
    
    probability_of_success = Column(
        Float,
        nullable=True,
        comment="Probability of success (0-100)"
    )
    
    # Sensitivity variables
    sensitivity_variables = Column(
        JSONB,
        nullable=True,
        comment="Variables used in sensitivity analysis"
    )
    
    # Monte Carlo results
    monte_carlo_results = Column(
        JSONB,
        nullable=True,
        comment="Monte Carlo simulation results"
    )
    
    # Comparison data
    comparison_data = Column(
        JSONB,
        nullable=True,
        comment="Data for scenario comparison"
    )
    
    # Metadata
    is_active = Column(
        Boolean,
        default=True,
        nullable=False,
        comment="Whether scenario is active"
    )
    
    is_default = Column(
        Boolean,
        default=False,
        nullable=False,
        comment="Whether this is the default scenario"
    )
    
    # Relationships
    underwriting = relationship("Underwriting", back_populates="scenarios")
    
    def __init__(self, **kwargs):
        """Initialize scenario with default values."""
        super().__init__(**kwargs)
        if not self.params_json:
            self.params_json = {}
    
    @property
    def total_return(self) -> Optional[float]:
        """Calculate total return."""
        if self.cash_on_cash_return and self.internal_rate_of_return:
            return (self.cash_on_cash_return + self.internal_rate_of_return) / 2
        return self.cash_on_cash_return or self.internal_rate_of_return
    
    @property
    def risk_adjusted_return(self) -> Optional[float]:
        """Calculate risk-adjusted return."""
        if self.total_return and self.risk_score:
            # Simple risk adjustment
            risk_factor = (100 - self.risk_score) / 100
            return self.total_return * risk_factor
        return self.total_return
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert scenario to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['total_return'] = self.total_return
        data['risk_adjusted_return'] = self.risk_adjusted_return
        
        return data
    
    def __repr__(self) -> str:
        """String representation of scenario."""
        return f"<Scenario(id={self.id}, name='{self.name}', type='{self.scenario_type}')>"
