import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'
import { Providers } from './providers'
import { Header } from '@/components/Header'
import { Suspense } from 'react'
import { NextIntlClientProvider } from 'next-intl'
import { getMessages } from 'next-intl/server'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'MPC Engine - Math, Physics, Chemistry Animations',
  description: 'Interactive educational animations for math, physics, and chemistry',
}

function LoadingFallback() {
  return (
    <div className="flex items-center justify-center min-h-16 bg-white border-b">
      <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-purple-600"></div>
    </div>
  )
}

export default async function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  // Load English messages only
  const messages = await getMessages({ locale: 'en' });

  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className} suppressHydrationWarning>
        <NextIntlClientProvider messages={messages} locale="en">
          <Providers>
            <Suspense fallback={<LoadingFallback />}>
              <Header />
            </Suspense>
            <main className="min-h-screen">
              <Suspense fallback={<div className="flex justify-center p-8"><div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600"></div></div>}>
                {children}
              </Suspense>
            </main>
          </Providers>
        </NextIntlClientProvider>
      </body>
    </html>
  )
}