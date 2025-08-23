# YieldScout AI Frontend

Next.js 14 frontend application for the AI native investment discovery and underwriting platform.

## Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Custom component library
- **State Management**: React hooks + Context
- **Icons**: Heroicons
- **Forms**: React Hook Form + Zod validation

## Getting Started

### Prerequisites

- Node.js 18+ 
- pnpm (recommended) or npm

### Installation

```bash
# Install dependencies
pnpm install

# Set up environment variables
cp ../../env.example .env.local
```

### Development

```bash
# Start development server
pnpm dev

# Build for production
pnpm build

# Start production server
pnpm start

# Run type checking
pnpm type-check

# Run linting
pnpm lint

# Run formatting
pnpm format
```

### Environment Variables

Create a `.env.local` file with the following variables:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_URL=http://localhost:3000
```

## Project Structure

```
src/
├── app/                    # Next.js App Router pages
│   ├── (auth)/            # Authentication routes
│   ├── dashboard/         # Dashboard pages
│   ├── properties/        # Property management
│   ├── underwriting/      # Underwriting tools
│   ├── analytics/         # Analytics and reports
│   ├── pipeline/          # Deal pipeline
│   └── about/             # About page
├── components/            # Reusable UI components
│   ├── ui/               # Base UI components
│   ├── layout/           # Layout components
│   └── providers/        # Context providers
├── lib/                  # Utility functions
├── types/                # TypeScript type definitions
└── styles/               # Global styles
```

## Key Features

- **Responsive Design**: Mobile-first approach with Tailwind CSS
- **Dark Mode**: Built-in dark/light theme support
- **Type Safety**: Full TypeScript coverage
- **Performance**: Optimized with Next.js 14 features
- **Accessibility**: WCAG 2.1 AA compliant components

## Development Guidelines

### Component Structure

```tsx
// components/ui/Button.tsx
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'outline';
  size?: 'sm' | 'md' | 'lg';
  children: React.ReactNode;
  // ... other props
}

export const Button = ({ variant = 'primary', size = 'md', children, ...props }: ButtonProps) => {
  return (
    <button 
      className={cn(buttonVariants({ variant, size }))}
      {...props}
    >
      {children}
    </button>
  );
};
```

### Styling Guidelines

- Use Tailwind CSS utility classes
- Follow the design system tokens
- Maintain consistent spacing and typography
- Use CSS custom properties for theme values

### State Management

- Use React hooks for local state
- Use Context for global state
- Keep state as close to where it's used as possible
- Use TypeScript for type safety

## Testing

```bash
# Run unit tests
pnpm test

# Run tests in watch mode
pnpm test:watch

# Run tests with coverage
pnpm test:coverage
```

## Deployment

The application is configured for deployment on Vercel:

1. Connect your repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on push to main branch

## Troubleshooting

### Common Issues

1. **Port 3000 already in use**: Change port in `package.json` scripts
2. **TypeScript errors**: Run `pnpm type-check` to identify issues
3. **Styling issues**: Ensure Tailwind CSS is properly configured

### Getting Help

- Check the [Next.js documentation](https://nextjs.org/docs)
- Review the [Tailwind CSS documentation](https://tailwindcss.com/docs)
- Open an issue in the repository
