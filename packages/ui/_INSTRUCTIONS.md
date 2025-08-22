# UI Package - Shared Components

This package contains reusable UI components for the YieldScout AI platform.

## Purpose
- Shared design system components
- Consistent styling and behavior across the application
- Real estate-specific UI patterns

## Structure
```
packages/ui/
├── src/
│   ├── components/     # React components
│   ├── hooks/         # Custom React hooks
│   ├── utils/         # Utility functions
│   └── types/         # TypeScript definitions
├── dist/              # Built components
└── package.json       # Package configuration
```

## Components to Implement
- Button variants (primary, secondary, destructive, etc.)
- Form components (Input, Select, Textarea, etc.)
- Data display (Cards, Tables, Lists)
- Navigation (Header, Sidebar, Breadcrumbs)
- Feedback (Alerts, Toasts, Loading states)
- Real estate specific (Property cards, Financial metrics, Maps)

## Guidelines
- Use Tailwind CSS for styling
- Implement dark/light theme support
- Ensure WCAG 2.1 AA accessibility
- Include proper TypeScript types
- Add comprehensive documentation
