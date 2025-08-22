import type { Metadata } from 'next';
import { Inter, Poppins } from 'next/font/google';
import './globals.css';

// Import providers and components
import { Providers } from '@/components/providers';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { Toaster } from '@/components/ui/Toaster';

// Font configurations
const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
});

const poppins = Poppins({
  subsets: ['latin'],
  weight: ['400', '500', '600', '700'],
  variable: '--font-poppins',
  display: 'swap',
});

// Metadata for SEO
export const metadata: Metadata = {
  title: {
    default: 'YieldScout AI - Real Estate Investment Finder',
    template: '%s | YieldScout AI',
  },
  description: 'Find, underwrite, and close high alpha deals—faster and with evidence. AI native investment discovery and underwriting platform for residential and commercial real estate.',
  keywords: [
    'real estate investment',
    'property analysis',
    'investment underwriting',
    'deal sourcing',
    'commercial real estate',
    'residential real estate',
    'property valuation',
    'investment calculator',
    'real estate AI',
    'property market analysis'
  ],
  authors: [{ name: 'YieldScout AI Team' }],
  creator: 'YieldScout AI',
  publisher: 'YieldScout AI',
  formatDetection: {
    email: false,
    address: false,
    telephone: false,
  },
  metadataBase: new URL(process.env.NEXT_PUBLIC_APP_URL || 'https://yieldscout.ai'),
  alternates: {
    canonical: '/',
  },
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: 'https://yieldscout.ai',
    title: 'YieldScout AI - Real Estate Investment Finder',
    description: 'Find, underwrite, and close high alpha deals—faster and with evidence.',
    siteName: 'YieldScout AI',
    images: [
      {
        url: '/og-image.png',
        width: 1200,
        height: 630,
        alt: 'YieldScout AI - Real Estate Investment Platform',
      },
    ],
  },
  twitter: {
    card: 'summary_large_image',
    title: 'YieldScout AI - Real Estate Investment Finder',
    description: 'Find, underwrite, and close high alpha deals—faster and with evidence.',
    images: ['/og-image.png'],
    creator: '@yieldscoutai',
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
  verification: {
    google: process.env.NEXT_PUBLIC_GOOGLE_VERIFICATION,
  },
};

// Root layout component
export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} ${poppins.variable}`}>
      <head>
        {/* Preconnect to external domains for performance */}
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link rel="preconnect" href="https://api.mapbox.com" />
        <link rel="preconnect" href="https://maps.googleapis.com" />
        
        {/* Favicon and app icons */}
        <link rel="icon" href="/favicon.ico" />
        <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
        <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
        <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
        <link rel="manifest" href="/site.webmanifest" />
        
        {/* Theme color for mobile browsers */}
        <meta name="theme-color" content="#0ea5e9" />
        <meta name="msapplication-TileColor" content="#0ea5e9" />
      </head>
      
      <body className={`${inter.className} antialiased bg-white dark:bg-gray-900 text-gray-900 dark:text-gray-100`}>
        {/* Providers wrapper for global state and context */}
        <Providers>
          {/* Main application structure */}
          <div className="min-h-screen flex flex-col">
            {/* Header navigation */}
            <Header />
            
            {/* Main content area */}
            <main className="flex-1">
              {children}
            </main>
            
            {/* Footer */}
            <Footer />
          </div>
          
          {/* Toast notifications */}
          <Toaster />
        </Providers>
      </body>
    </html>
  );
}
