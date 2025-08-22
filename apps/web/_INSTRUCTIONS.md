# Frontend Web Application - Next.js 14

This is the main frontend application for YieldScout AI, built with Next.js 14 and React 18.

## Purpose
- User interface for real estate investment analysis
- Deal discovery and mapping interface
- Property analysis and underwriting workbench
- Document intelligence viewer
- Investment committee memo builder

## Structure
```
apps/web/src/
├── app/              # Next.js 14 app directory (routing)
├── components/       # React components
├── hooks/           # Custom React hooks
├── lib/             # Utility functions
├── stores/          # State management (Zustand)
├── types/           # TypeScript definitions
└── styles/          # Global styles and Tailwind config
```

## Key Features to Implement
- **Deal Map & Filters**: Interactive map with property search
- **Comp Studio**: Comparable property analysis
- **Underwriting Workbench**: Financial modeling interface
- **Document Intelligence**: T12, rent roll, OM parsing viewer
- **IC Memo Builder**: Investment committee memo generation
- **Pipeline Management**: Deal tracking and task management

## Guidelines
- Use Next.js 14 App Router
- Implement responsive design with Tailwind CSS
- Ensure WCAG 2.1 AA accessibility
- Use TypeScript for type safety
- Implement proper error handling and loading states
