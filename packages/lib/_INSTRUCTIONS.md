# Lib Package - Shared Utilities

This package contains shared utilities, types, and configurations used across the monorepo.

## Purpose
- Common utility functions and helpers
- Shared TypeScript type definitions
- API client configurations
- Constants and enums

## Structure
```
packages/lib/
├── src/
│   ├── utils/         # Utility functions
│   ├── types/         # TypeScript definitions
│   ├── api/           # API client configurations
│   ├── constants/     # Application constants
│   └── validation/    # Shared validation schemas
├── dist/              # Built utilities
└── package.json       # Package configuration
```

## Utilities to Implement
- Real estate calculation functions (cap rate, DSCR, etc.)
- Date and currency formatting utilities
- API client with authentication
- Error handling and logging utilities
- Validation schemas for common data types
- Type definitions for properties, underwriting, etc.

## Guidelines
- Keep utilities pure and testable
- Use TypeScript for type safety
- Include comprehensive documentation
- Follow real estate domain conventions
- Ensure cross-platform compatibility
