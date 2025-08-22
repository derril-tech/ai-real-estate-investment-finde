"""
YieldScout AI - Underwriting Pydantic Schemas
Request and response models for underwriting API endpoints
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, validator
from decimal import Decimal
import uuid

# Base Underwriting Schema
class UnderwritingBase(BaseModel):
    """Base underwriting schema with common fields."""
    
    property_id: uuid.UUID = Field(..., description="Property ID for analysis")
    
    # Purchase assumptions
    purchase_price: Decimal = Field(..., ge=0, description="Purchase price")
    down_payment_percent: float = Field(..., ge=0, le=100, description="Down payment percentage")
    loan_amount: Optional[Decimal] = Field(None, ge=0, description="Loan amount")
    interest_rate: float = Field(..., ge=0, le=20, description="Interest rate percentage")
    loan_term_years: int = Field(..., ge=1, le=50, description="Loan term in years")
    loan_type: str = Field(..., description="Type of loan (conventional, FHA, VA, etc.)")
    
    # Income assumptions
    gross_monthly_rent: Decimal = Field(..., ge=0, description="Gross monthly rent")
    other_income: Optional[Decimal] = Field(0, ge=0, description="Other monthly income")
    vacancy_rate: float = Field(..., ge=0, le=100, description="Vacancy rate percentage")
    management_fee_percent: float = Field(..., ge=0, le=100, description="Property management fee percentage")
    
    # Expense assumptions
    property_taxes: Optional[Decimal] = Field(None, ge=0, description="Annual property taxes")
    insurance: Optional[Decimal] = Field(None, ge=0, description="Annual insurance cost")
    hoa_fees: Optional[Decimal] = Field(None, ge=0, description="Monthly HOA fees")
    utilities: Optional[Decimal] = Field(None, ge=0, description="Monthly utilities cost")
    maintenance_percent: float = Field(..., ge=0, le=100, description="Maintenance percentage of gross rent")
    repairs_percent: float = Field(..., ge=0, le=100, description="Repairs percentage of gross rent")
    landscaping: Optional[Decimal] = Field(None, ge=0, description="Monthly landscaping cost")
    pest_control: Optional[Decimal] = Field(None, ge=0, description="Monthly pest control cost")
    other_expenses: Optional[Decimal] = Field(None, ge=0, description="Other monthly expenses")
    
    # Market assumptions
    appreciation_rate: float = Field(..., ge=-50, le=50, description="Annual appreciation rate percentage")
    rent_growth_rate: float = Field(..., ge=-50, le=50, description="Annual rent growth rate percentage")
    expense_growth_rate: float = Field(..., ge=-50, le=50, description="Annual expense growth rate percentage")
    holding_period_years: int = Field(..., ge=1, le=50, description="Expected holding period in years")
    
    # Exit assumptions
    selling_costs_percent: float = Field(..., ge=0, le=20, description="Selling costs percentage")
    capital_gains_tax_rate: float = Field(..., ge=0, le=50, description="Capital gains tax rate percentage")
    
    # Analysis parameters
    analysis_name: Optional[str] = Field(None, max_length=200, description="Name for this analysis")
    analysis_notes: Optional[str] = Field(None, description="Notes about the analysis")
    
    # Scenario settings
    include_tax_analysis: bool = Field(True, description="Include tax analysis in calculations")
    include_amortization: bool = Field(True, description="Include loan amortization in calculations")
    include_appreciation: bool = Field(True, description="Include property appreciation in calculations")
    
    @validator('loan_amount')
    def validate_loan_amount(cls, v, values):
        """Validate loan amount matches purchase price and down payment."""
        purchase_price = values.get('purchase_price')
        down_payment_percent = values.get('down_payment_percent')
        
        if purchase_price and down_payment_percent:
            expected_loan = purchase_price * (1 - down_payment_percent / 100)
            if v and abs(v - expected_loan) > 1:  # Allow $1 tolerance for rounding
                raise ValueError("Loan amount must match purchase price minus down payment")
        
        return v or expected_loan if purchase_price and down_payment_percent else v

# Create Underwriting Schema
class UnderwritingCreate(UnderwritingBase):
    """Schema for creating a new underwriting analysis."""
    
    @validator('purchase_price')
    def validate_purchase_price(cls, v):
        """Validate purchase price is reasonable."""
        if v <= 0:
            raise ValueError("Purchase price must be positive")
        if v > 100000000:  # $100M limit
            raise ValueError("Purchase price seems unreasonably high")
        return v
    
    @validator('gross_monthly_rent')
    def validate_rent_reasonable(cls, v, values):
        """Validate rent is reasonable for the property."""
        purchase_price = values.get('purchase_price')
        if purchase_price and v:
            annual_rent = v * 12
            annual_rent_to_price = (annual_rent / purchase_price) * 100
            if annual_rent_to_price > 20:  # More than 20% annual return
                raise ValueError("Rent seems unreasonably high for the purchase price")
            if annual_rent_to_price < 2:  # Less than 2% annual return
                raise ValueError("Rent seems unreasonably low for the purchase price")
        return v

# Update Underwriting Schema
class UnderwritingUpdate(BaseModel):
    """Schema for updating an existing underwriting analysis."""
    
    # Purchase assumptions
    purchase_price: Optional[Decimal] = Field(None, ge=0, description="Purchase price")
    down_payment_percent: Optional[float] = Field(None, ge=0, le=100, description="Down payment percentage")
    loan_amount: Optional[Decimal] = Field(None, ge=0, description="Loan amount")
    interest_rate: Optional[float] = Field(None, ge=0, le=20, description="Interest rate percentage")
    loan_term_years: Optional[int] = Field(None, ge=1, le=50, description="Loan term in years")
    loan_type: Optional[str] = Field(None, description="Type of loan")
    
    # Income assumptions
    gross_monthly_rent: Optional[Decimal] = Field(None, ge=0, description="Gross monthly rent")
    other_income: Optional[Decimal] = Field(None, ge=0, description="Other monthly income")
    vacancy_rate: Optional[float] = Field(None, ge=0, le=100, description="Vacancy rate percentage")
    management_fee_percent: Optional[float] = Field(None, ge=0, le=100, description="Property management fee percentage")
    
    # Expense assumptions
    property_taxes: Optional[Decimal] = Field(None, ge=0, description="Annual property taxes")
    insurance: Optional[Decimal] = Field(None, ge=0, description="Annual insurance cost")
    hoa_fees: Optional[Decimal] = Field(None, ge=0, description="Monthly HOA fees")
    utilities: Optional[Decimal] = Field(None, ge=0, description="Monthly utilities cost")
    maintenance_percent: Optional[float] = Field(None, ge=0, le=100, description="Maintenance percentage")
    repairs_percent: Optional[float] = Field(None, ge=0, le=100, description="Repairs percentage")
    landscaping: Optional[Decimal] = Field(None, ge=0, description="Monthly landscaping cost")
    pest_control: Optional[Decimal] = Field(None, ge=0, description="Monthly pest control cost")
    other_expenses: Optional[Decimal] = Field(None, ge=0, description="Other monthly expenses")
    
    # Market assumptions
    appreciation_rate: Optional[float] = Field(None, ge=-50, le=50, description="Annual appreciation rate percentage")
    rent_growth_rate: Optional[float] = Field(None, ge=-50, le=50, description="Annual rent growth rate percentage")
    expense_growth_rate: Optional[float] = Field(None, ge=-50, le=50, description="Annual expense growth rate percentage")
    holding_period_years: Optional[int] = Field(None, ge=1, le=50, description="Expected holding period in years")
    
    # Exit assumptions
    selling_costs_percent: Optional[float] = Field(None, ge=0, le=20, description="Selling costs percentage")
    capital_gains_tax_rate: Optional[float] = Field(None, ge=0, le=50, description="Capital gains tax rate percentage")
    
    # Analysis parameters
    analysis_name: Optional[str] = Field(None, max_length=200, description="Name for this analysis")
    analysis_notes: Optional[str] = Field(None, description="Notes about the analysis")
    
    # Scenario settings
    include_tax_analysis: Optional[bool] = Field(None, description="Include tax analysis in calculations")
    include_amortization: Optional[bool] = Field(None, description="Include loan amortization in calculations")
    include_appreciation: Optional[bool] = Field(None, description="Include property appreciation in calculations")

# Underwriting Scenario Schema
class UnderwritingScenario(BaseModel):
    """Schema for underwriting scenario analysis."""
    
    scenario_name: str = Field(..., max_length=200, description="Name of the scenario")
    scenario_description: Optional[str] = Field(None, description="Description of the scenario")
    
    # Modified assumptions for this scenario
    purchase_price: Optional[Decimal] = Field(None, ge=0, description="Modified purchase price")
    gross_monthly_rent: Optional[Decimal] = Field(None, ge=0, description="Modified gross monthly rent")
    interest_rate: Optional[float] = Field(None, ge=0, le=20, description="Modified interest rate")
    vacancy_rate: Optional[float] = Field(None, ge=0, le=100, description="Modified vacancy rate")
    appreciation_rate: Optional[float] = Field(None, ge=-50, le=50, description="Modified appreciation rate")
    rent_growth_rate: Optional[float] = Field(None, ge=-50, le=50, description="Modified rent growth rate")
    expense_growth_rate: Optional[float] = Field(None, ge=-50, le=50, description="Modified expense growth rate")
    
    # Additional scenario-specific assumptions
    additional_assumptions: Optional[Dict[str, Any]] = Field(None, description="Additional scenario assumptions")

# Cash Flow Schema
class CashFlow(BaseModel):
    """Schema for cash flow data."""
    
    year: int = Field(..., description="Year of the cash flow")
    month: Optional[int] = Field(None, ge=1, le=12, description="Month (if monthly data)")
    
    # Income
    gross_rent: Decimal = Field(..., description="Gross monthly/annual rent")
    other_income: Decimal = Field(..., description="Other income")
    total_income: Decimal = Field(..., description="Total income")
    
    # Expenses
    property_taxes: Decimal = Field(..., description="Property taxes")
    insurance: Decimal = Field(..., description="Insurance")
    hoa_fees: Decimal = Field(..., description="HOA fees")
    utilities: Decimal = Field(..., description="Utilities")
    maintenance: Decimal = Field(..., description="Maintenance costs")
    repairs: Decimal = Field(..., description="Repair costs")
    landscaping: Decimal = Field(..., description="Landscaping costs")
    pest_control: Decimal = Field(..., description="Pest control costs")
    management_fees: Decimal = Field(..., description="Property management fees")
    other_expenses: Decimal = Field(..., description="Other expenses")
    total_expenses: Decimal = Field(..., description="Total expenses")
    
    # Debt service
    principal_payment: Decimal = Field(..., description="Principal payment")
    interest_payment: Decimal = Field(..., description="Interest payment")
    total_debt_service: Decimal = Field(..., description="Total debt service")
    
    # Net cash flow
    net_operating_income: Decimal = Field(..., description="Net operating income")
    cash_flow_before_tax: Decimal = Field(..., description="Cash flow before tax")
    cash_flow_after_tax: Optional[Decimal] = Field(None, description="Cash flow after tax")
    
    # Accumulated values
    accumulated_cash_flow: Decimal = Field(..., description="Accumulated cash flow")
    remaining_loan_balance: Decimal = Field(..., description="Remaining loan balance")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
        json_encoders = {
            Decimal: lambda v: float(v)
        }

# Underwriting Results Schema
class UnderwritingResults(BaseModel):
    """Schema for underwriting analysis results."""
    
    # Key metrics
    cap_rate: float = Field(..., description="Capitalization rate percentage")
    cash_on_cash_return: float = Field(..., description="Cash on cash return percentage")
    total_return: float = Field(..., description="Total return percentage")
    internal_rate_of_return: float = Field(..., description="Internal rate of return percentage")
    net_present_value: Decimal = Field(..., description="Net present value")
    
    # Debt service coverage
    dscr: float = Field(..., description="Debt service coverage ratio")
    breakeven_occupancy: float = Field(..., description="Breakeven occupancy percentage")
    
    # Profitability metrics
    gross_rent_multiplier: float = Field(..., description="Gross rent multiplier")
    price_per_sqft: Optional[float] = Field(None, description="Price per square foot")
    rent_per_sqft: Optional[float] = Field(None, description="Rent per square foot")
    
    # Investment analysis
    payback_period_years: float = Field(..., description="Payback period in years")
    equity_build_up: Decimal = Field(..., description="Equity build up over holding period")
    total_profit: Decimal = Field(..., description="Total profit over holding period")
    
    # Risk metrics
    risk_score: float = Field(..., ge=0, le=100, description="Risk score (0-100)")
    investment_grade: str = Field(..., description="Investment grade (A, B, C, D)")
    
    # Cash flow data
    monthly_cash_flows: List[CashFlow] = Field(..., description="Monthly cash flow projections")
    annual_cash_flows: List[CashFlow] = Field(..., description="Annual cash flow projections")
    
    # Sensitivity analysis
    sensitivity_data: Optional[Dict[str, Any]] = Field(None, description="Sensitivity analysis results")
    
    # Scenario analysis
    scenario_results: Optional[Dict[str, Any]] = Field(None, description="Scenario analysis results")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
        json_encoders = {
            Decimal: lambda v: float(v)
        }

# Underwriting Response Schema
class UnderwritingResponse(BaseModel):
    """Schema for underwriting response data."""
    
    id: uuid.UUID = Field(..., description="Underwriting analysis ID")
    property_id: uuid.UUID = Field(..., description="Property ID")
    
    # Analysis metadata
    analysis_name: Optional[str] = Field(None, description="Name of the analysis")
    analysis_notes: Optional[str] = Field(None, description="Analysis notes")
    status: str = Field(..., description="Analysis status")
    
    # Input assumptions
    purchase_price: Decimal = Field(..., description="Purchase price")
    down_payment_percent: float = Field(..., description="Down payment percentage")
    loan_amount: Decimal = Field(..., description="Loan amount")
    interest_rate: float = Field(..., description="Interest rate percentage")
    loan_term_years: int = Field(..., description="Loan term in years")
    gross_monthly_rent: Decimal = Field(..., description="Gross monthly rent")
    
    # Results
    results: UnderwritingResults = Field(..., description="Underwriting analysis results")
    
    # Timestamps
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    # Audit trail
    created_by: Optional[uuid.UUID] = Field(None, description="User who created the analysis")
    updated_by: Optional[uuid.UUID] = Field(None, description="User who last updated the analysis")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v),
            Decimal: lambda v: float(v)
        }

# Scenario Analysis Response Schema
class ScenarioAnalysisResponse(BaseModel):
    """Schema for scenario analysis response."""
    
    base_scenario: UnderwritingResponse = Field(..., description="Base scenario results")
    scenarios: List[Dict[str, Any]] = Field(..., description="Scenario analysis results")
    comparison_data: Dict[str, Any] = Field(..., description="Scenario comparison data")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True

# Sensitivity Analysis Response Schema
class SensitivityAnalysisResponse(BaseModel):
    """Schema for sensitivity analysis response."""
    
    variable_name: str = Field(..., description="Variable being analyzed")
    base_value: float = Field(..., description="Base value of the variable")
    sensitivity_data: List[Dict[str, Any]] = Field(..., description="Sensitivity analysis data points")
    impact_metrics: Dict[str, Any] = Field(..., description="Impact on key metrics")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True

# Cash Flow Projection Response Schema
class CashFlowProjectionResponse(BaseModel):
    """Schema for cash flow projection response."""
    
    property_id: uuid.UUID = Field(..., description="Property ID")
    underwriting_id: uuid.UUID = Field(..., description="Underwriting analysis ID")
    projection_years: int = Field(..., description="Number of years projected")
    
    # Cash flow data
    monthly_cash_flows: List[CashFlow] = Field(..., description="Monthly cash flow projections")
    annual_cash_flows: List[CashFlow] = Field(..., description="Annual cash flow projections")
    
    # Summary metrics
    total_cash_flow: Decimal = Field(..., description="Total cash flow over projection period")
    average_monthly_cash_flow: Decimal = Field(..., description="Average monthly cash flow")
    cash_flow_volatility: float = Field(..., description="Cash flow volatility measure")
    
    # Tax analysis (if included)
    tax_analysis: Optional[Dict[str, Any]] = Field(None, description="Tax analysis results")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True
        json_encoders = {
            uuid.UUID: lambda v: str(v),
            Decimal: lambda v: float(v)
        }
