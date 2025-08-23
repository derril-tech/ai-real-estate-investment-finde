# Shared Types Package

This package contains shared TypeScript types and interfaces used across the YieldScout AI platform.

## Purpose

- Provide consistent type definitions for frontend and backend
- Ensure type safety across the entire application
- Centralize common interfaces and schemas

## Structure

```
src/
├── index.ts          # Main export file
├── property.ts       # Property-related types
├── underwriting.ts   # Underwriting and financial types
├── user.ts          # User and organization types
└── common.ts        # Common utility types
```

## Development Guidelines

### Adding New Types

1. Create a new file in `src/` for domain-specific types
2. Export types from the new file
3. Add export to `src/index.ts`
4. Update this file with documentation

### Type Naming Conventions

- Use PascalCase for interfaces and types
- Use descriptive names that indicate purpose
- Prefix with domain when needed (e.g., `PropertyStatus`, `UserRole`)

### Example

```typescript
// src/property.ts
export interface Property {
  id: string;
  address: string;
  // ... other fields
}

export type PropertyStatus = 'active' | 'pending' | 'sold';
```

## Usage

```typescript
// In frontend or backend
import { Property, PropertyStatus } from '@yieldscout/types';
```

## Build

```bash
pnpm build  # Build TypeScript to JavaScript
pnpm dev    # Watch mode for development
```

## CLAUDE_TASK:

- Add new domain types as needed
- Ensure all types are properly exported
- Keep types in sync with API schemas
- Add JSDoc comments for complex types
