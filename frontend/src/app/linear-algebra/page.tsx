'use client';

import { useTranslations } from 'next-intl';
import dynamic from 'next/dynamic';
import { Suspense } from 'react';

// Dynamic imports to prevent hydration issues with Framer Motion
const LinearAlgebraHero = dynamic(() => import('@/components/linear-algebra/LinearAlgebraHero'), {
  ssr: false,
  loading: () => (
    <div className="bg-gradient-to-br from-purple-900 to-blue-900 text-white min-h-[60vh] flex items-center justify-center">
      <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-white"></div>
    </div>
  )
});

const LinearAlgebraFeatures = dynamic(() => import('@/components/linear-algebra/LinearAlgebraFeatures'), {
  ssr: false,
  loading: () => (
    <div className="py-20 flex justify-center">
      <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600"></div>
    </div>
  )
});

const LinearAlgebraStudio = dynamic(() => import('@/components/linear-algebra/LinearAlgebraStudio'), {
  ssr: false,
  loading: () => (
    <div className="py-20 flex justify-center">
      <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600"></div>
    </div>
  )
});

export default function LinearAlgebraPage() {
  const t = useTranslations();

  return (
    <div className="min-h-screen">
      <Suspense fallback={
        <div className="bg-gradient-to-br from-purple-900 to-blue-900 text-white min-h-[60vh] flex items-center justify-center">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-white"></div>
        </div>
      }>
        <LinearAlgebraHero />
      </Suspense>
      
      <Suspense fallback={
        <div className="py-20 flex justify-center">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600"></div>
        </div>
      }>
        <LinearAlgebraFeatures />
      </Suspense>

      <Suspense fallback={
        <div className="py-20 flex justify-center">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-purple-600"></div>
        </div>
      }>
        <LinearAlgebraStudio />
      </Suspense>
    </div>
  );
}