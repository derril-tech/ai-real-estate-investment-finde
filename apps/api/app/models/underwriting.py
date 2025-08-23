"""
YieldScout AI - Underwriting Database Model
Comprehensive underwriting analysis and financial modeling
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum, Integer, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import enum
import uuid

from app.models.base import Base

class UnderwritingStatus(str, enum.Enum):
    """Underwriting analysis status."""
    DRAFT = "draft"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    REVIEWED = "reviewed"
    APPROVED = "approved"
    REJECTED = "rejected"

class UnderwritingType(str, enum.Enum):
    """Types of underwriting analysis."""
    ACQUISITION = "acquisition"
    REFINANCE = "refinance"
    DEVELOPMENT = "development"
    REHAB = "rehab"
    BRIDGE = "bridge"
    PERMANENT = "permanent"

class Underwriting(Base):
    """
    Underwriting model for comprehensive financial analysis.
    
    Stores underwriting inputs, outputs, assumptions, and analysis
    results for real estate investment decision support.
    """
    
    # Property relationship
    property_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        index=True,
        comment="ID of the property being underwritten"
    )
    
    # Analysis metadata
    underwriting_type = Column(
        Enum(UnderwritingType),
        nullable=False,
        comment="Type of underwriting analysis"
    )
    
    status = Column(
        Enum(UnderwritingStatus),
        default=UnderwritingStatus.DRAFT,
        nullable=False,
        comment="Underwriting status"
    )
    
    version = Column(
        Integer,
        default=1,
        nullable=False,
        comment="Version number of this underwriting"
    )
    
    # Inputs - Property and Market Data
    inputs_json = Column(
        JSONB,
        nullable=False,
        comment="All underwriting inputs and assumptions"
    )
    
    # Purchase/Investment Inputs
    purchase_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Purchase price"
    )
    
    down_payment = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Down payment amount"
    )
    
    loan_amount = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Loan amount"
    )
    
    # Financing Inputs
    interest_rate = Column(
        Float,
        nullable=True,
        comment="Interest rate (annual)"
    )
    
    loan_term = Column(
        Integer,
        nullable=True,
        comment="Loan term in years"
    )
    
    loan_type = Column(
        String(50),
        nullable=True,
        comment="Type of loan (conventional, FHA, etc.)"
    )
    
    # Income Inputs
    gross_rent = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Gross monthly rent"
    )
    
    other_income = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Other monthly income"
    )
    
    vacancy_rate = Column(
        Float,
        nullable=True,
        comment="Vacancy rate (percentage)"
    )
    
    # Expense Inputs
    property_taxes = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Annual property taxes"
    )
    
    insurance = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Annual insurance"
    )
    
    utilities = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Monthly utilities"
    )
    
    maintenance = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Monthly maintenance"
    )
    
    property_management = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Monthly property management"
    )
    
    hoa_fees = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Monthly HOA fees"
    )
    
    # Rehab/Development Inputs
    rehab_costs = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Total rehab costs"
    )
    
    after_repair_value = Column(
        Numeric(12, 2),
        nullable=True,
        comment="After repair value"
    )
    
    holding_costs = Column(
        Numeric(10, 2),
        nullable=True,
        comment="Monthly holding costs"
    )
    
    # Outputs - Financial Metrics
    outputs_json = Column(
        JSONB,
        nullable=True,
        comment="All calculated outputs and metrics"
    )
    
    # Cash Flow Metrics
    net_operating_income = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Net operating income (annual)"
    )
    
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
    
    # Return Metrics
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
    
    total_return = Column(
        Float,
        nullable=True,
        comment="Total return (percentage)"
    )
    
    # Debt Service Metrics
    debt_service_coverage_ratio = Column(
        Float,
        nullable=True,
        comment="Debt service coverage ratio"
    )
    
    loan_to_value = Column(
        Float,
        nullable=True,
        comment="Loan to value ratio (percentage)"
    )
    
    # Break-even Analysis
    cash_flow_break_even = Column(
        Float,
        nullable=True,
        comment="Cash flow break-even occupancy rate"
    )
    
    total_break_even = Column(
        Float,
        nullable=True,
        comment="Total break-even occupancy rate"
    )
    
    # Assumptions and Scenarios
    assumptions_json = Column(
        JSONB,
        nullable=True,
        comment="Key assumptions and scenario parameters"
    )
    
    # Sensitivity Analysis
    sensitivity_analysis = Column(
        JSONB,
        nullable=True,
        comment="Sensitivity analysis results"
    )
    
    # Monte Carlo Simulation
    monte_carlo_results = Column(
        JSONB,
        nullable=True,
        comment="Monte Carlo simulation results"
    )
    
    # Risk Assessment
    risk_score = Column(
        Float,
        nullable=True,
        comment="Overall risk score (0-100)"
    )
    
    risk_factors = Column(
        JSONB,
        nullable=True,
        comment="Key risk factors identified"
    )
    
    # AI Analysis
    ai_analysis = Column(
        JSONB,
        nullable=True,
        comment="AI analysis of underwriting"
    )
    
    # Quality and Validation
    data_quality_score = Column(
        Float,
        nullable=True,
        comment="Data quality score (0-100)"
    )
    
    confidence_score = Column(
        Float,
        nullable=True,
        comment="Confidence in analysis (0-100)"
    )
    
    # Review and Approval
    reviewed_by = Column(
        UUID(as_uuid=True),
        nullable=True,
        comment="User who reviewed this underwriting"
    )
    
    reviewed_at = Column(
        DateTime(timezone=True),
        nullable=True,
        comment="When underwriting was reviewed"
    )
    
    review_notes = Column(
        Text,
        nullable=True,
        comment="Review notes and comments"
    )
    
    # Relationships
    property = relationship("Property", back_populates="underwritings")
    scenarios = relationship("Scenario", back_populates="underwriting")
    
    def __init__(self, **kwargs):
        """Initialize underwriting with default values."""
        super().__init__(**kwargs)
        if not self.inputs_json:
            self.inputs_json = {}
        if not self.assumptions_json:
            self.assumptions_json = {}
    
    @property
    def total_investment(self) -> Optional[float]:
        """Calculate total investment (down payment + closing costs)."""
        if self.down_payment:
            closing_costs = self.inputs_json.get('closing_costs', 0)
            return float(self.down_payment + closing_costs)
        return None
    
    @property
    def monthly_debt_service(self) -> Optional[float]:
        """Calculate monthly debt service."""
        if self.loan_amount and self.interest_rate and self.loan_term:
            # Simple monthly payment calculation
            monthly_rate = self.interest_rate / 12 / 100
            num_payments = self.loan_term * 12
            if monthly_rate > 0:
                payment = self.loan_amount * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)
                return float(payment)
        return None
    
    @property
    def gross_rent_multiplier(self) -> Optional[float]:
        """Calculate gross rent multiplier."""
        if self.purchase_price and self.gross_rent:
            annual_rent = self.gross_rent * 12
            if annual_rent > 0:
                return float(self.purchase_price / annual_rent)
        return None
    
    @property
    def price_per_sqft(self) -> Optional[float]:
        """Calculate price per square foot."""
        if self.property and self.property.square_feet and self.property.square_feet > 0:
            price = self.purchase_price or self.property.list_price
            if price:
                return float(price / self.property.square_feet)
        return None
    
    def calculate_cash_flow(self) -> float:
        """Calculate monthly cash flow."""
        # Gross income
        gross_income = (self.gross_rent or 0) + (self.other_income or 0)
        
        # Vacancy loss
        vacancy_loss = gross_income * (self.vacancy_rate or 0) / 100
        
        # Effective gross income
        effective_gross_income = gross_income - vacancy_loss
        
        # Operating expenses
        monthly_expenses = (
            (self.property_taxes or 0) / 12 +
            (self.insurance or 0) / 12 +
            (self.utilities or 0) +
            (self.maintenance or 0) +
            (self.property_management or 0) +
            (self.hoa_fees or 0)
        )
        
        # Net operating income
        noi = effective_gross_income - monthly_expenses
        
        # Debt service
        debt_service = self.monthly_debt_service or 0
        
        # Cash flow
        cash_flow = noi - debt_service
        
        return float(cash_flow)
    
    def calculate_cash_on_cash(self) -> Optional[float]:
        """Calculate cash on cash return."""
        if self.total_investment and self.total_investment > 0:
            annual_cash_flow = self.calculate_cash_flow() * 12
            return (annual_cash_flow / self.total_investment) * 100
        return None
    
    def calculate_cap_rate(self) -> Optional[float]:
        """Calculate capitalization rate."""
        if self.purchase_price and self.purchase_price > 0:
            annual_noi = self.net_operating_income or (self.calculate_cash_flow() * 12 + (self.monthly_debt_service or 0) * 12)
            if annual_noi:
                return (annual_noi / self.purchase_price) * 100
        return None
    
    def to_dict(self, include_sensitive: bool = False) -> dict:
        """Convert underwriting to dictionary."""
        data = super().to_dict()
        
        # Add calculated properties
        data['total_investment'] = self.total_investment
        data['monthly_debt_service'] = self.monthly_debt_service
        data['gross_rent_multiplier'] = self.gross_rent_multiplier
        data['price_per_sqft'] = self.price_per_sqft
        data['calculated_cash_flow'] = self.calculate_cash_flow()
        data['calculated_cash_on_cash'] = self.calculate_cash_on_cash()
        data['calculated_cap_rate'] = self.calculate_cap_rate()
        
        return data
    
    def __repr__(self) -> str:
        """String representation of underwriting."""
        return f"<Underwriting(id={self.id}, property_id={self.property_id}, type='{self.underwriting_type}', status='{self.status}')>"
