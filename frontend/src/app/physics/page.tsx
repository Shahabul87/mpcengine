'use client';

import { useState } from 'react';
import dynamic from 'next/dynamic';
import { useQuery } from '@tanstack/react-query';
import { scenesApi } from '@/lib/api';
import ClientOnly from '@/components/ClientOnly';

// Dynamic imports for components with Framer Motion to prevent hydration issues
const PhysicsHero = dynamic(() => import('@/components/physics/PhysicsHero'), {
  ssr: false,
  loading: () => (
    <div className="relative overflow-hidden">
      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 lg:py-32">
        <div className="text-center">
          <h1 className="text-5xl lg:text-7xl font-bold text-white mb-6">
            Interactive Physics
            <span className="block text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-600">
              Animations
            </span>
          </h1>
          <p className="text-xl lg:text-2xl text-gray-300 mb-8 max-w-3xl mx-auto">
            Explore physics concepts from mechanics to quantum theory with interactive, 
            customizable animations designed for educational excellence.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <div className="px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg font-semibold text-lg shadow-xl animate-pulse">
              🚀 Loading Physics Studio...
            </div>
          </div>
        </div>
      </div>
    </div>
  )
});

const PhysicsFeatures = dynamic(() => import('@/components/physics/PhysicsFeatures'), {
  ssr: false,
  loading: () => <div className="py-20 animate-pulse bg-gray-800/20" />
});

const PhysicsAnimationStudio = dynamic(() => import('@/components/physics/PhysicsAnimationStudio'), {
  ssr: false,
  loading: () => (
    <div className="min-h-screen bg-gradient-to-br from-indigo-900 via-purple-900 to-pink-900 flex items-center justify-center">
      <div className="text-center">
        <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-white mx-auto mb-4"></div>
        <p className="text-white text-xl">Loading Physics Studio...</p>
      </div>
    </div>
  )
});

export default function PhysicsPage() {
  const [showStudio, setShowStudio] = useState(false);

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-900 via-purple-900 to-pink-900">
      {!showStudio ? (
        <>
          {/* Hero Section */}
          <PhysicsHero onGetStarted={() => setShowStudio(true)} />
          
          {/* Features Section */}
          <PhysicsFeatures />
          
          {/* Footer */}
          <footer className="bg-gray-900 border-t border-gray-800">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
              <div className="text-center text-gray-400">
                <p>© 2025 MPC Engine. Interactive Physics Education Platform.</p>
              </div>
            </div>
          </footer>
        </>
      ) : (
        <PhysicsAnimationStudio onBack={() => setShowStudio(false)} />
      )}
    </div>
  );
}