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
