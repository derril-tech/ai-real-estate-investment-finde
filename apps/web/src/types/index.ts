// YieldScout AI - TypeScript Type Definitions

// =============================================================================
// CORE TYPES
// =============================================================================

export interface User {
    id: string;
    email: string;
    name: string;
    organization_id: string;
    role: UserRole;
    is_active: boolean;
    last_login?: string;
    created_at: string;
    updated_at: string;
}

export type UserRole = 'admin' | 'analyst' | 'viewer';

export interface Organization {
    id: string;
    name: string;
    subscription_plan: SubscriptionPlan;
    settings: OrganizationSettings;
    created_at: string;
    updated_at: string;
}

export type SubscriptionPlan = 'free' | 'professional' | 'enterprise';

export interface OrganizationSettings {
    features: {
        mls_integration: boolean;
        str_mode: boolean;
        document_ai: boolean;
        geocoding: boolean;
    };
    limits: {
        properties_per_month: number;
        documents_per_month: number;
        team_members: number;
    };
}

// =============================================================================
// PROPERTY TYPES
// =============================================================================

export interface Property {
    id: string;
    address: string;
    property_type: PropertyType;
    listing_price: number;
    sqft: number;
    beds: number;
    baths: number;
    year_built: number;
    lot_size: number;
    coordinates: Coordinates;
    images: string[];
    status: PropertyStatus;
    description?: string;
    features: string[];
    zoning?: string;
    tax_assessment?: TaxAssessment;
    source: PropertySource;
    organization_id: string;
    created_at: string;
    updated_at: string;
}

export type PropertyType = 'residential' | 'commercial' | 'industrial' | 'land';

export type PropertyStatus = 'active' | 'pending' | 'sold' | 'withdrawn';

export type PropertySource = 'mls' | 'broker' | 'off_market' | 'upload';

export interface Coordinates {
    lat: number;
    lng: number;
}

export interface TaxAssessment {
    land_value: number;
    improvement_value: number;
    total_value: number;
}

export interface PropertyImage {
    id: string;
    property_id: string;
    url: string;
    caption?: string;
    order: number;
    is_primary: boolean;
}

export interface PropertyFeature {
    id: string;
    property_id: string;
    feature_type: string;
    value: string;
    description?: string;
}

// =============================================================================
// COMPARABLE TYPES
// =============================================================================

export interface Comparable {
    id: string;
    subject_property_id: string;
    comp_property_id: string;
    distance_miles: number;
    similarity_score: number;
    sale_date: string;
    sale_price: number;
    sqft: number;
    beds: number;
    baths: number;
    adjustments: CompAdjustments;
    adjusted_price: number;
    confidence_score: number;
}

export interface CompAdjustments {
    sqft: number;
    beds: number;
    baths: number;
    condition: number;
    location: number;
    [key: string]: number;
}

export interface CompAnalysis {
    id: string;
    property_id: string;
    analysis_type: 'sales_comparison' | 'income_capitalization' | 'cost_approach';
    estimated_value: number;
    confidence_score: number;
    comps_used: number;
    adjustments: CompAdjustments;
    confidence_band: {
        low: number;
        high: number;
    };
    method: string;
    created_at: string;
}

// =============================================================================
// VALUATION TYPES
// =============================================================================

export interface Valuation {
    id: string;
    property_id: string;
    avm_price: number;
    confidence_band_low: number;
    confidence_band_high: number;
    method: ValuationMethod;
    model_version: string;
    created_at: string;
}

export type ValuationMethod = 'sales_comparison' | 'income_capitalization' | 'cost_approach' | 'hybrid';

// =============================================================================
// UNDERWRITING TYPES
// =============================================================================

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

export interface CashFlow {
    id: string;
    underwriting_id: string;
    period: 'monthly' | 'annual';
    income: number;
    expenses: number;
    net: number;
    year: number;
    month?: number;
}

// =============================================================================
// DOCUMENT TYPES
// =============================================================================

export interface Document {
    id: string;
    filename: string;
    file_url: string;
    document_type: DocumentType;
    property_id?: string;
    user_id: string;
    status: DocumentStatus;
    file_size: number;
    pages: number;
    uploaded_at: string;
}

export type DocumentType = 't12' | 'rent_roll' | 'offering_memo' | 'inspection_report' | 'other';

export type DocumentStatus = 'uploading' | 'processing' | 'completed' | 'failed';

export interface DocumentAnalysis {
    id: string;
    document_id: string;
    analysis_type: DocumentType;
    confidence: number;
    extracted_data: Record<string, any>;
    key_metrics: Record<string, number>;
    anomalies: DocumentAnomaly[];
    citations: DocumentCitation[];
    processed_at: string;
}

export interface DocumentAnomaly {
    type: string;
    description: string;
    severity: 'low' | 'medium' | 'high';
    line_number?: number;
}

export interface DocumentCitation {
    text: string;
    page: number;
    line: number;
    confidence: number;
}

// =============================================================================
// MEMO TYPES
// =============================================================================

export interface Memo {
    id: string;
    property_id: string;
    user_id: string;
    template: string;
    status: MemoStatus;
    content: MemoContent;
    pdf_url?: string;
    word_count: number;
    generated_at: string;
}

export type MemoStatus = 'draft' | 'generating' | 'completed' | 'published';

export interface MemoContent {
    executive_summary: string;
    property_analysis: string;
    financial_analysis: string;
    risk_assessment: string;
    recommendation: string;
    [key: string]: string;
}

export interface MemoSection {
    id: string;
    memo_id: string;
    name: string;
    content: string;
    citations: DocumentCitation[];
    status: 'draft' | 'completed';
}

// =============================================================================
// PIPELINE TYPES
// =============================================================================

export interface Pipeline {
    id: string;
    name: string;
    organization_id: string;
    stages: PipelineStage[];
    created_at: string;
}

export interface PipelineStage {
    id: string;
    pipeline_id: string;
    property_id: string;
    stage_name: string;
    status: PipelineStatus;
    added_at: string;
    moved_at: string;
    notes?: string;
}

export type PipelineStatus = 'prospecting' | 'under_review' | 'underwriting' | 'offer' | 'due_diligence' | 'closing';

export interface PipelineTask {
    id: string;
    pipeline_stage_id: string;
    title: string;
    description: string;
    assigned_to?: string;
    due_date?: string;
    status: TaskStatus;
    priority: TaskPriority;
}

export type TaskStatus = 'pending' | 'in_progress' | 'completed' | 'cancelled';

export type TaskPriority = 'low' | 'medium' | 'high' | 'urgent';

// =============================================================================
// ANALYTICS TYPES
// =============================================================================

export interface MarketAnalytics {
    market_id: string;
    market_name: string;
    analysis_date: string;
    metrics: MarketMetrics;
    forecasts: MarketForecasts;
    risk_factors: RiskFactor[];
}

export interface MarketMetrics {
    median_price: number;
    price_trend: string;
    inventory: number;
    days_on_market: number;
    cap_rate_range: {
        min: number;
        max: number;
        avg: number;
    };
    rent_growth: string;
}

export interface MarketForecasts {
    price_growth_1y: string;
    price_growth_3y: string;
    rent_growth_1y: string;
}

export interface RiskFactor {
    factor: string;
    impact: 'low' | 'medium' | 'high';
    description: string;
}

// =============================================================================
// ALERT TYPES
// =============================================================================

export interface Alert {
    id: string;
    user_id: string;
    name: string;
    criteria: AlertCriteria;
    notification_frequency: NotificationFrequency;
    notification_method: NotificationMethod;
    is_active: boolean;
    last_sent?: string;
    created_at: string;
}

export interface AlertCriteria {
    location?: string;
    property_type?: PropertyType;
    price_min?: number;
    price_max?: number;
    beds_min?: number;
    beds_max?: number;
    cap_rate_min?: number;
    cap_rate_max?: number;
    [key: string]: any;
}

export type NotificationFrequency = 'immediate' | 'hourly' | 'daily' | 'weekly';

export type NotificationMethod = 'email' | 'push' | 'sms';

// =============================================================================
// API TYPES
// =============================================================================

export interface ApiResponse<T> {
    data: T;
    message?: string;
    success: boolean;
}

export interface PaginatedResponse<T> {
    data: T[];
    pagination: {
        page: number;
        limit: number;
        total: number;
        pages: number;
    };
}

export interface ApiError {
    code: string;
    message: string;
    details?: any;
    request_id?: string;
}

// =============================================================================
// FORM TYPES
// =============================================================================

export interface PropertySearchFilters {
    location?: string;
    property_type?: PropertyType[];
    price_min?: number;
    price_max?: number;
    sqft_min?: number;
    sqft_max?: number;
    beds_min?: number;
    beds_max?: number;
    baths_min?: number;
    baths_max?: number;
    cap_rate_min?: number;
    cap_rate_max?: number;
    radius?: number;
}

export interface UnderwritingFormData {
    purchase_price: number;
    down_payment_percent: number;
    interest_rate: number;
    loan_term_years: number;
    monthly_rent: number;
    property_tax_rate: number;
    insurance_rate: number;
    property_management_rate: number;
    vacancy_rate: number;
    maintenance_rate: number;
    hoa_fees: number;
    utilities: number;
    appreciation_rate: number;
    exit_cap_rate: number;
    holding_period_years: number;
}

// =============================================================================
// UI TYPES
// =============================================================================

export interface Toast {
    id: string;
    type: 'success' | 'error' | 'warning' | 'info';
    title: string;
    message?: string;
    duration?: number;
}

export interface Modal {
    id: string;
    type: string;
    props: Record<string, any>;
    isOpen: boolean;
}

export interface LoadingState {
    isLoading: boolean;
    error?: string;
}

// =============================================================================
// UTILITY TYPES
// =============================================================================

export type Optional<T, K extends keyof T> = Omit<T, K> & Partial<Pick<T, K>>;

export type Required<T, K extends keyof T> = T & Required<Pick<T, K>>;

export type DeepPartial<T> = {
    [P in keyof T]?: T[P] extends object ? DeepPartial<T[P]> : T[P];
};

export type NonNullable<T> = {
    [P in keyof T]: NonNullable<T[P]>;
};
