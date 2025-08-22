# Components Directory Instructions

This directory contains all React components for the YieldScout AI frontend application.

## 📁 Directory Structure

```
components/
├── ui/           # Base UI components (buttons, inputs, cards, etc.)
├── layout/       # Layout components (header, sidebar, footer, navigation)
├── forms/        # Form components and validation
├── maps/         # Map and geospatial components
├── charts/       # Data visualization components
├── property/     # Property-specific components
└── providers/    # Context providers and state management
```

## 🎯 Component Guidelines

### 1. UI Components (`/ui`)
**Purpose**: Reusable base components that follow the design system.

**TODO: Create these components:**
- [ ] Button (with variants: primary, secondary, outline, ghost, link)
- [ ] Input (text, number, select, textarea, file upload)
- [ ] Card (with header, content, footer variants)
- [ ] Badge (status indicators, labels)
- [ ] Modal (dialog, confirmation, form modals)
- [ ] Dropdown (select, menu, multi-select)
- [ ] Tabs (horizontal, vertical)
- [ ] Accordion (collapsible sections)
- [ ] Table (sortable, paginated, with actions)
- [ ] Pagination
- [ ] Loading states (spinner, skeleton, progress)
- [ ] Toast notifications
- [ ] Tooltip
- [ ] Date picker
- [ ] Range slider

**Requirements:**
- Use TypeScript with proper prop interfaces
- Support dark/light theme
- Include accessibility attributes (ARIA labels, keyboard navigation)
- Add hover and focus states
- Include loading and disabled states
- Use Tailwind CSS classes from the design system

### 2. Layout Components (`/layout`)
**Purpose**: Page structure and navigation components.

**TODO: Create these components:**
- [ ] Header (with logo, navigation, user menu, search)
- [ ] Sidebar (collapsible, with navigation items)
- [ ] Footer (with links, copyright, social media)
- [ ] Navigation (breadcrumbs, pagination, tabs)
- [ ] Main layout wrapper
- [ ] Dashboard layout (with sidebar and main content)
- [ ] Property detail layout
- [ ] Underwriting workbench layout

**Requirements:**
- Responsive design (mobile-first)
- Collapsible sidebar for mobile
- User authentication state handling
- Active navigation highlighting
- Search functionality integration

### 3. Form Components (`/forms`)
**Purpose**: Form components with validation and state management.

**TODO: Create these components:**
- [ ] Property search form (with filters)
- [ ] Underwriting calculator form
- [ ] User registration/login forms
- [ ] Property upload form
- [ ] Alert creation form
- [ ] Memo generation form
- [ ] Document upload form
- [ ] Settings forms

**Requirements:**
- Use React Hook Form for form management
- Zod schema validation
- Error handling and display
- Loading states during submission
- Auto-save functionality where appropriate
- Field-level validation with real-time feedback

### 4. Map Components (`/maps`)
**Purpose**: Geospatial and mapping functionality.

**TODO: Create these components:**
- [ ] Property map (with markers, clustering)
- [ ] Heat map (market analysis)
- [ ] Draw tools (polygon, radius search)
- [ ] Layer controls (schools, transit, crime)
- [ ] Property detail map
- [ ] Market boundaries map
- [ ] Comp analysis map
- [ ] Geocoding search

**Requirements:**
- Use Mapbox GL JS for mapping
- Support multiple map layers
- Interactive drawing tools
- Property clustering for performance
- Real-time data updates
- Mobile touch support

### 5. Chart Components (`/charts`)
**Purpose**: Data visualization and analytics.

**TODO: Create these components:**
- [ ] Cash flow chart (monthly/annual)
- [ ] IRR sensitivity chart
- [ ] Cap rate comparison chart
- [ ] Market trend charts
- [ ] Property performance dashboard
- [ ] Portfolio analysis charts
- [ ] Comp analysis charts
- [ ] ROI waterfall chart

**Requirements:**
- Use Recharts for charting
- Responsive design
- Interactive tooltips
- Export functionality (PNG, PDF)
- Dark/light theme support
- Real-time data updates

### 6. Property Components (`/property`)
**Purpose**: Property-specific display and interaction components.

**TODO: Create these components:**
- [ ] Property card (list view)
- [ ] Property detail view
- [ ] Property image gallery
- [ ] Property stats display
- [ ] Comp analysis display
- [ ] Underwriting results display
- [ ] Property comparison tool
- [ ] Property notes/annotations

**Requirements:**
- Optimized image loading
- Lazy loading for performance
- Interactive elements (favorites, notes)
- Share functionality
- Print-friendly layouts

### 7. Providers (`/providers`)
**Purpose**: Context providers for global state management.

**TODO: Create these components:**
- [ ] AuthProvider (user authentication state)
- [ ] ThemeProvider (dark/light theme)
- [ ] MapProvider (map state and controls)
- [ ] PropertyProvider (property data and filters)
- [ ] NotificationProvider (toast notifications)
- [ ] LoadingProvider (global loading states)

## 🛠️ Development Guidelines

### Component Structure
```typescript
// Example component structure
interface ComponentProps {
  // Define all props with TypeScript
  variant?: 'primary' | 'secondary';
  size?: 'sm' | 'md' | 'lg';
  disabled?: boolean;
  children?: React.ReactNode;
}

export const Component: React.FC<ComponentProps> = ({
  variant = 'primary',
  size = 'md',
  disabled = false,
  children,
  ...props
}) => {
  // Component logic here
  
  return (
    <div 
      className={cn(
        'base-classes',
        variantClasses[variant],
        sizeClasses[size],
        disabled && 'disabled-classes'
      )}
      {...props}
    >
      {children}
    </div>
  );
};
```

### Styling Guidelines
- Use Tailwind CSS utility classes
- Create custom CSS only when necessary
- Use CSS variables for design tokens
- Support dark mode with `dark:` prefixes
- Use responsive classes (`sm:`, `md:`, `lg:`)

### Accessibility Requirements
- Include proper ARIA labels
- Support keyboard navigation
- Provide focus indicators
- Use semantic HTML elements
- Test with screen readers

### Performance Considerations
- Use React.memo for expensive components
- Implement lazy loading for images
- Use virtualization for long lists
- Optimize re-renders with useMemo/useCallback
- Bundle size optimization

### Testing Requirements
- Unit tests for all components
- Integration tests for form flows
- E2E tests for critical user journeys
- Accessibility testing
- Cross-browser compatibility

## 📋 Component Checklist

Before creating any component, ensure:

- [ ] TypeScript interfaces defined
- [ ] Props validation implemented
- [ ] Accessibility attributes added
- [ ] Responsive design implemented
- [ ] Dark mode support added
- [ ] Loading states handled
- [ ] Error states handled
- [ ] Unit tests written
- [ ] Storybook story created (if applicable)
- [ ] Documentation updated

## 🔗 Integration Points

### State Management
- Use Zustand for global state
- Use React Query for server state
- Use React Hook Form for form state

### API Integration
- Use API client from `/packages/lib`
- Handle loading and error states
- Implement optimistic updates

### Design System
- Follow Tailwind configuration
- Use design tokens consistently
- Maintain component consistency

This directory is the foundation of the user interface. All components should be built with reusability, accessibility, and performance in mind.
