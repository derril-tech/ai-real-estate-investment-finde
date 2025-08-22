'use client';

import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';
import { useState } from 'react';
import { Toaster } from 'react-hot-toast';

// TODO: Import actual providers when they're created
// import { AuthProvider } from './AuthProvider';
// import { ThemeProvider } from './ThemeProvider';
// import { MapProvider } from './MapProvider';
// import { PropertyProvider } from './PropertyProvider';

interface ProvidersProps {
    children: React.ReactNode;
}

export function Providers({ children }: ProvidersProps) {
    // Create a new QueryClient instance for each session
    const [queryClient] = useState(
        () =>
            new QueryClient({
                defaultOptions: {
                    queries: {
                        // Time in milliseconds that data is considered fresh
                        staleTime: 5 * 60 * 1000, // 5 minutes
                        // Time in milliseconds that data is cached
                        gcTime: 10 * 60 * 1000, // 10 minutes (formerly cacheTime)
                        // Retry failed requests
                        retry: (failureCount, error: any) => {
                            // Don't retry on 4xx errors
                            if (error?.status >= 400 && error?.status < 500) {
                                return false;
                            }
                            // Retry up to 3 times for other errors
                            return failureCount < 3;
                        },
                        // Refetch on window focus
                        refetchOnWindowFocus: false,
                    },
                    mutations: {
                        // Retry failed mutations
                        retry: (failureCount, error: any) => {
                            // Don't retry on 4xx errors
                            if (error?.status >= 400 && error?.status < 500) {
                                return false;
                            }
                            // Retry up to 2 times for other errors
                            return failureCount < 2;
                        },
                    },
                },
            })
    );

    return (
        <QueryClientProvider client={queryClient}>
            {/* TODO: Add actual providers when they're created */}
            {/* <AuthProvider> */}
            {/* <ThemeProvider> */}
            {/* <MapProvider> */}
            {/* <PropertyProvider> */}

            {children}

            {/* Toast notifications */}
            <Toaster
                position="top-right"
                toastOptions={{
                    duration: 4000,
                    style: {
                        background: 'var(--color-background)',
                        color: 'var(--color-foreground)',
                        border: '1px solid var(--color-border)',
                    },
                    success: {
                        iconTheme: {
                            primary: 'var(--color-success-500)',
                            secondary: 'var(--color-background)',
                        },
                    },
                    error: {
                        iconTheme: {
                            primary: 'var(--color-danger-500)',
                            secondary: 'var(--color-background)',
                        },
                    },
                }}
            />

            {/* React Query DevTools (only in development) */}
            {process.env.NODE_ENV === 'development' && (
                <ReactQueryDevtools initialIsOpen={false} />
            )}

            {/* TODO: Close providers */}
            {/* </PropertyProvider> */}
            {/* </MapProvider> */}
            {/* </ThemeProvider> */}
            {/* </AuthProvider> */}
        </QueryClientProvider>
    );
}
