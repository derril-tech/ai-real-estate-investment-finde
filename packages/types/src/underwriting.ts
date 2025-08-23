export interface Underwriting {
    id: string;
    property_id: string;
    user_id: string;
    status: UnderwritingStatus;
    inputs: UnderwritingInputs;
    outputs: UnderwritingOutputs;
    scenarios: UnderwritingScenario[];
    sensitivity_analysis: SensitivityAnalysis;
    created_at: string;
    updated_at: string;
}

export type UnderwritingStatus = 'draft' | 'in_progress' | 'completed' | 'archived';

export interface UnderwritingInputs {
    purchase_price: number;
    down_payment_percent: number;
    interest_rate: number;
    loan_term_years: number;
    property_tax_rate: number;
    insurance_rate: number;
    property_management_rate: number;
    vacancy_rate: number;
    maintenance_rate: number;
    hoa_fees: number;
    utilities: number;
    monthly_rent: number;
    appreciation_rate: number;
    exit_cap_rate: number;
    holding_period_years: number;
}

export interface UnderwritingOutputs {
    loan_amount: number;
    monthly_payment: number;
    dscr: number;
    cash_on_cash: number;
    irr: number;
    cap_rate: number;
    break_even_ratio: number;
    payback_period: number;
}

export interface UnderwritingScenario {
    id: string;
    underwriting_id: string;
    name: string;
    inputs: Partial<UnderwritingInputs>;
    outputs: Partial<UnderwritingOutputs>;
    is_base_case: boolean;
}

export interface SensitivityAnalysis {
    rent_variance: Record<string, { irr: number; dscr: number }>;
    interest_rate_variance: Record<string, { irr: number; dscr: number }>;
    price_variance: Record<string, { irr: number; dscr: number }>;
}
