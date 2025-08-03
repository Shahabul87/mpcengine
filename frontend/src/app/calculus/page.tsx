'use client';

import { useState } from 'react';
import IntegrationEngine from '@/components/engines/IntegrationEngine';
import DifferentiationEngine from '@/components/engines/DifferentiationEngine';
import LimitsEngine from '@/components/engines/LimitsEngine';

type EngineType = 'integration' | 'differentiation' | 'limits' | null;

export default function CalculusPage() {
  const [selectedEngine, setSelectedEngine] = useState<EngineType>(null);

  const engines = [
    {
      id: 'integration' as EngineType,
      title: 'Integration',
      description: 'Visualize integrals, Riemann sums, and area under curves',
      icon: '∫',
      color: 'from-blue-500 to-blue-600',
    },
    {
      id: 'differentiation' as EngineType,
      title: 'Differentiation',
      description: 'Explore derivatives, tangent lines, and rates of change',
      icon: 'dℱ/dx',
      color: 'from-green-500 to-green-600',
    },
    {
      id: 'limits' as EngineType,
      title: 'Limits & Continuity',
      description: 'Understand limits, continuity, and discontinuities',
      icon: 'lim',
      color: 'from-purple-500 to-purple-600',
    },
  ];

  if (selectedEngine) {
    return (
      <div className="min-h-screen bg-gray-900">
        <div className="bg-gray-800/50 backdrop-blur-sm border-b border-gray-700">
          <div className="max-w-7xl mx-auto px-4 py-4">
            <button
              onClick={() => setSelectedEngine(null)}
              className="text-gray-400 hover:text-white transition-colors flex items-center gap-2"
            >
              ← Back to Calculus Engines
            </button>
          </div>
        </div>
        
        {selectedEngine === 'integration' && <IntegrationEngine />}
        {selectedEngine === 'differentiation' && <DifferentiationEngine />}
        {selectedEngine === 'limits' && <LimitsEngine />}
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      <div className="max-w-7xl mx-auto px-4 py-16">
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-white mb-4">
            Calculus Animation Engines
          </h1>
          <p className="text-xl text-gray-300">
            Choose an engine to explore calculus concepts with interactive visualizations
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {engines.map((engine) => (
            <button
              key={engine.id}
              onClick={() => setSelectedEngine(engine.id)}
              className="group relative overflow-hidden rounded-2xl bg-gray-800 p-8 hover:transform hover:scale-105 transition-all duration-300"
            >
              <div className={`absolute inset-0 bg-gradient-to-br ${engine.color} opacity-0 group-hover:opacity-10 transition-opacity duration-300`} />
              
              <div className="relative z-10">
                <div className="text-6xl mb-4">{engine.icon}</div>
                <h2 className="text-2xl font-bold text-white mb-2">
                  {engine.title}
                </h2>
                <p className="text-gray-400">
                  {engine.description}
                </p>
              </div>

              <div className="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                <div className={`h-full bg-gradient-to-r ${engine.color}`} />
              </div>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}