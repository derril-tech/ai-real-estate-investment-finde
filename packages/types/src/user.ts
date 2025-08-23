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
