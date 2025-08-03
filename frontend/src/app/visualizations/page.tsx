'use client';

import Link from 'next/link';
import { 
  CalculatorIcon, 
  BeakerIcon, 
  SparklesIcon, 
  ChartBarIcon,
  AcademicCapIcon,
  CubeIcon,
  GlobeAmericasIcon,
  BoltIcon
} from '@heroicons/react/24/outline';

const subjects = [
  {
    id: 'calculus',
    name: 'Calculus',
    description: 'Limits, derivatives, integrals, and infinite series',
    icon: CalculatorIcon,
    color: 'from-blue-500 to-blue-600',
    engines: [
      { name: 'Integration', path: '/calculus/integration' },
      { name: 'Differentiation', path: '/calculus/differentiation' },
      { name: 'Limits & Continuity', path: '/calculus/limits' },
      { name: 'Series & Sequences', path: '/calculus/series' },
    ]
  },
  {
    id: 'statistics',
    name: 'Statistics',
    description: 'Probability, distributions, hypothesis testing, and data analysis',
    icon: ChartBarIcon,
    color: 'from-purple-500 to-purple-600',
    engines: [
      { name: 'Basic Statistics', path: '/statistics/basic' },
      { name: 'Probability Distributions', path: '/statistics/distributions' },
      { name: 'Hypothesis Testing', path: '/statistics/hypothesis' },
      { name: 'Regression Analysis', path: '/statistics/regression' },
    ]
  },
  {
    id: 'fourier',
    name: 'Fourier Analysis',
    description: 'Fourier series, transforms, and signal processing',
    icon: SparklesIcon,
    color: 'from-green-500 to-green-600',
    engines: [
      { name: 'Fourier Series', path: '/fourier/series' },
      { name: 'Fourier Transform', path: '/fourier/transform' },
      { name: 'Epicycles', path: '/fourier/epicycles' },
      { name: 'Signal Processing', path: '/fourier/signals' },
    ]
  },
  {
    id: 'chemistry',
    name: 'Chemistry',
    description: 'Atomic structure, bonding, reactions, and molecular dynamics',
    icon: BeakerIcon,
    color: 'from-red-500 to-red-600',
    engines: [
      { name: 'Atomic Structure', path: '/chemistry/atomic' },
      { name: 'Chemical Bonding', path: '/chemistry/bonding' },
      { name: 'Molecular Geometry', path: '/chemistry/molecular' },
      { name: 'Chemical Reactions', path: '/chemistry/reactions' },
      { name: 'Gas Laws', path: '/chemistry/gases' },
    ]
  },
  {
    id: 'physics',
    name: 'Physics',
    description: 'Mechanics, waves, electromagnetics, and thermodynamics',
    icon: BoltIcon,
    color: 'from-orange-500 to-orange-600',
    engines: [
      { name: 'Classical Mechanics', path: '/physics/mechanics' },
      { name: 'Waves & Oscillations', path: '/physics/waves' },
      { name: 'Electromagnetics', path: '/physics/electromagnetic' },
      { name: 'Thermodynamics', path: '/physics/thermodynamics' },
      { name: 'Optics', path: '/physics/optics' },
    ]
  },
  {
    id: 'mathematics',
    name: 'General Mathematics',
    description: 'Algebra, geometry, trigonometry, and more',
    icon: AcademicCapIcon,
    color: 'from-teal-500 to-teal-600',
    engines: [
      { name: 'Basic Functions', path: '/mathematics/functions' },
      { name: 'Trigonometry', path: '/mathematics/trigonometry' },
      { name: 'Linear Algebra', path: '/mathematics/linear-algebra' },
      { name: 'Complex Numbers', path: '/mathematics/complex' },
    ]
  },
];

export default function VisualizationsPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      <div className="max-w-7xl mx-auto px-4 py-12">
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-white mb-4">
            Educational Visualization Engines
          </h1>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            Explore interactive animations for mathematics, physics, chemistry, and statistics.
            Each engine provides full parameter control for customized learning experiences.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {subjects.map((subject) => {
            const Icon = subject.icon;
            return (
              <div
                key={subject.id}
                className="bg-gray-800/50 backdrop-blur-sm rounded-2xl border border-gray-700 hover:border-gray-600 transition-all duration-300 overflow-hidden group"
              >
                <div className={`h-2 bg-gradient-to-r ${subject.color}`} />
                <div className="p-6">
                  <div className="flex items-center mb-4">
                    <div className={`p-3 rounded-xl bg-gradient-to-r ${subject.color} mr-4`}>
                      <Icon className="h-8 w-8 text-white" />
                    </div>
                    <h2 className="text-2xl font-bold text-white">{subject.name}</h2>
                  </div>
                  
                  <p className="text-gray-400 mb-6">{subject.description}</p>
                  
                  <div className="space-y-2">
                    {subject.engines.map((engine) => (
                      <Link
                        key={engine.path}
                        href={engine.path}
                        className="block px-4 py-2 rounded-lg bg-gray-700/50 hover:bg-gray-700 text-gray-300 hover:text-white transition-all duration-200 group-hover:translate-x-1"
                      >
                        <span className="flex items-center justify-between">
                          {engine.name}
                          <svg
                            className="w-4 h-4 opacity-50 group-hover:opacity-100"
                            fill="none"
                            stroke="currentColor"
                            viewBox="0 0 24 24"
                          >
                            <path
                              strokeLinecap="round"
                              strokeLinejoin="round"
                              strokeWidth={2}
                              d="M9 5l7 7-7 7"
                            />
                          </svg>
                        </span>
                      </Link>
                    ))}
                  </div>
                  
                  <div className="mt-6 pt-4 border-t border-gray-700">
                    <Link
                      href={`/${subject.id}`}
                      className={`inline-flex items-center justify-center w-full px-4 py-2 rounded-lg bg-gradient-to-r ${subject.color} text-white font-medium hover:opacity-90 transition-opacity`}
                    >
                      Explore All {subject.name}
                      <svg
                        className="w-4 h-4 ml-2"
                        fill="none"
                        stroke="currentColor"
                        viewBox="0 0 24 24"
                      >
                        <path
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          strokeWidth={2}
                          d="M13 7l5 5m0 0l-5 5m5-5H6"
                        />
                      </svg>
                    </Link>
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        <div className="mt-12 text-center">
          <p className="text-gray-400">
            Powered by Manim Community Edition • Real-time parameter control • Export capabilities
          </p>
        </div>
      </div>
    </div>
  );
}