import { render, screen } from '@testing-library/react';
import { PropertyCard } from '../../apps/web/src/components/property/PropertyCard';

// Mock data
const mockProperty = {
    id: 'test-property-1',
    address: '123 Main St, Austin, TX 78701',
    property_type: 'residential' as const,
    listing_price: 450000,
    sqft: 2200,
    beds: 3,
    baths: 2,
    year_built: 2015,
    lot_size: 5000,
    coordinates: { lat: 30.2672, lng: -97.7431 },
    images: ['https://example.com/prop1.jpg'],
    status: 'active' as const,
    description: 'Beautiful 3-bedroom home in downtown Austin',
    features: ['Hardwood floors', 'Granite countertops', 'Backyard'],
    zoning: 'SF-3',
    source: 'mls' as const,
    organization_id: 'org_001',
    created_at: '2024-01-15T10:00:00Z',
    updated_at: '2024-01-15T10:00:00Z'
};

describe('PropertyCard', () => {
    it('renders property information correctly', () => {
        render(<PropertyCard property={mockProperty} />);

        expect(screen.getByText('123 Main St, Austin, TX 78701')).toBeInTheDocument();
        expect(screen.getByText('$450,000')).toBeInTheDocument();
        expect(screen.getByText('3 beds')).toBeInTheDocument();
        expect(screen.getByText('2 baths')).toBeInTheDocument();
        expect(screen.getByText('2,200 sqft')).toBeInTheDocument();
    });

    it('displays property type badge', () => {
        render(<PropertyCard property={mockProperty} />);

        expect(screen.getByText('Residential')).toBeInTheDocument();
    });

    it('shows property status', () => {
        render(<PropertyCard property={mockProperty} />);

        expect(screen.getByText('Active')).toBeInTheDocument();
    });

    it('renders property image', () => {
        render(<PropertyCard property={mockProperty} />);

        const image = screen.getByAltText('Property image');
        expect(image).toBeInTheDocument();
        expect(image).toHaveAttribute('src', 'https://example.com/prop1.jpg');
    });
});
