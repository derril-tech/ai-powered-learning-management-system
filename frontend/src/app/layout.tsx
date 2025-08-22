import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';

// Import providers and components
import { Providers } from '@/components/providers/Providers';
import { Header } from '@/components/layout/Header';
import { Footer } from '@/components/layout/Footer';
import { Toaster } from '@/components/ui/Toaster';

// Font configuration for optimal readability
const inter = Inter({ 
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
});

// Metadata for SEO and accessibility
export const metadata: Metadata = {
  title: {
    default: 'AstraLearn AI - Self Optimizing Learning Management System',
    template: '%s | AstraLearn AI'
  },
  description: 'Teach less admin. Learn more. An AI powered LMS that personalizes pathways, automates grading & feedback, and turns every interaction into actionable insight.',
  keywords: [
    'learning management system',
    'AI education',
    'adaptive learning',
    'automated grading',
    'educational technology',
    'online learning',
    'course management',
    'student engagement'
  ],
  authors: [{ name: 'AstraLearn AI Team' }],
  creator: 'AstraLearn AI',
  publisher: 'AstraLearn AI',
  formatDetection: {
    email: false,
    address: false,
    telephone: false,
  },
  metadataBase: new URL(process.env.NEXT_PUBLIC_APP_URL || 'http://localhost:3000'),
  alternates: {
    canonical: '/',
  },
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: '/',
    title: 'AstraLearn AI - Self Optimizing Learning Management System',
    description: 'Teach less admin. Learn more. An AI powered LMS that personalizes pathways, automates grading & feedback.',
    siteName: 'AstraLearn AI',
    images: [
      {
        url: '/og-image.png',
        width: 1200,
        height: 630,
        alt: 'AstraLearn AI - Learning Management System',
      },
    ],
  },
  twitter: {
    card: 'summary_large_image',
    title: 'AstraLearn AI - Self Optimizing Learning Management System',
    description: 'Teach less admin. Learn more. An AI powered LMS that personalizes pathways, automates grading & feedback.',
    images: ['/og-image.png'],
    creator: '@astralearn_ai',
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
    google: process.env.GOOGLE_SITE_VERIFICATION,
  },
};

// Root layout component with providers and global structure
export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} antialiased`}>
      <head>
        {/* Preconnect to external domains for performance */}
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        
        {/* Favicon and app icons */}
        <link rel="icon" href="/favicon.ico" />
        <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
        <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
        <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
        <link rel="manifest" href="/site.webmanifest" />
        
        {/* Security headers */}
        <meta httpEquiv="X-UA-Compatible" content="IE=edge" />
        <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
        
        {/* Accessibility */}
        <meta name="theme-color" content="#0ea5e9" />
        <meta name="color-scheme" content="light dark" />
      </head>
      
      <body className={`${inter.className} min-h-screen bg-background font-sans antialiased`}>
        {/* Providers wrapper for global state and context */}
        <Providers>
          {/* Skip link for accessibility */}
          <a
            href="#main-content"
            className="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:px-4 focus:py-2 focus:bg-primary-600 focus:text-white focus:rounded-md"
          >
            Skip to main content
          </a>
          
          {/* Main layout structure */}
          <div className="flex min-h-screen flex-col">
            {/* Header component */}
            <Header />
            
            {/* Main content area */}
            <main id="main-content" className="flex-1">
              {children}
            </main>
            
            {/* Footer component */}
            <Footer />
          </div>
          
          {/* Toast notifications */}
          <Toaster />
        </Providers>
      </body>
    </html>
  );
}
