'use client';

import { useState, useEffect } from 'react';
import { useQuery } from '@tanstack/react-query';
import { scenesApi } from '@/lib/api';
import AnimationStudio from '@/components/AnimationStudio';
import Hero from '@/components/Hero';
import Features from '@/components/Features';
import { useTranslations } from 'next-intl';

export default function Home() {
  const t = useTranslations();
  const [showStudio, setShowStudio] = useState(false);

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      {!showStudio ? (
        <>
          {/* Hero Section */}
          <Hero onGetStarted={() => setShowStudio(true)} />
          
          {/* Features Section */}
          <Features />
          
          {/* Footer */}
          <footer className="bg-gray-900 border-t border-gray-800">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
              <div className="text-center text-gray-400">
                <p>{t('footer.copyright')}</p>
              </div>
            </div>
          </footer>
        </>
      ) : (
        <AnimationStudio onBack={() => setShowStudio(false)} />
      )}
    </div>
  );
}