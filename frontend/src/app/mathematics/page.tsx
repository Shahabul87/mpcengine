'use client';

import Link from 'next/link';
import { 
  AcademicCapIcon, 
  CalculatorIcon, 
  CubeIcon, 
  ChartPieIcon, 
  BeakerIcon, 
  ChartBarIcon,
  ScaleIcon,
  SparklesIcon,
  ArrowRightIcon,
  PlayIcon
} from '@heroicons/react/24/outline';

const featuredTopics = [
  {
    id: 'calculus',
    title: 'Calculus',
    description: 'Master the fundamental concepts of change and accumulation',
    longDescription: 'Explore limits, derivatives, integrals, and optimization through stunning visual animations',
    icon: CalculatorIcon,
    color: 'from-blue-500 to-indigo-600',
    href: '/calculus',
    difficulty: 'Advanced',
    lessons: 24,
    featured: true,
    topics: [
      'Limits & Continuity',
      'Derivatives & Applications', 
      'Integration Techniques',
      'Series & Sequences'
    ]
  },
  {
    id: 'fourier',
    title: 'Fourier Analysis',
    description: 'Unlock the secrets of frequency domain mathematics',
    longDescription: 'Discover how complex signals can be broken down into simple sine and cosine waves',
    icon: ScaleIcon,
    color: 'from-emerald-500 to-teal-600',
    href: '/fourier',
    difficulty: 'Advanced',
    lessons: 18,
    featured: true,
    topics: [
      'Fourier Series',
      'Fourier Transform',
      'Signal Processing',
      'Spectral Analysis'
    ]
  }
];

const additionalTopics = [
  {
    id: 'linear-algebra',
    title: 'Linear Algebra',
    description: 'Matrices, vectors, and transformations',
    icon: CubeIcon,
    color: 'from-violet-500 to-purple-600',
    href: '/linear-algebra',
    difficulty: 'Intermediate',
    lessons: 20,
    topics: ['Matrix Operations', 'Vector Spaces', 'Eigenvalues', 'Transformations']
  },
  {
    id: 'functions',
    title: 'Functions & Graphs',
    description: 'Polynomial, exponential, and logarithmic functions',
    icon: ChartBarIcon,
    color: 'from-orange-500 to-red-600',
    href: '/mathematics/functions',
    difficulty: 'Beginner',
    lessons: 16,
    topics: ['Polynomials', 'Exponentials', 'Logarithms', 'Rational Functions']
  },
  {
    id: 'trigonometry',
    title: 'Trigonometry',
    description: 'Trigonometric functions and identities',
    icon: ChartPieIcon,
    color: 'from-cyan-500 to-blue-600',
    href: '/mathematics/trigonometry',
    difficulty: 'Intermediate',
    lessons: 14,
    topics: ['Unit Circle', 'Trig Functions', 'Identities', 'Applications']
  },
  {
    id: 'complex',
    title: 'Complex Numbers',
    description: 'Complex plane and applications',
    icon: AcademicCapIcon,
    color: 'from-pink-500 to-rose-600',
    href: '/mathematics/complex',
    difficulty: 'Advanced',
    lessons: 12,
    topics: ['Complex Plane', 'Operations', 'Euler\'s Formula', 'Applications']
  }
];

const getDifficultyColor = (difficulty: string) => {
  switch (difficulty) {
    case 'Beginner': return 'bg-green-500/20 text-green-400 border-green-500/30';
    case 'Intermediate': return 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30';
    case 'Advanced': return 'bg-red-500/20 text-red-400 border-red-500/30';
    default: return 'bg-gray-500/20 text-gray-400 border-gray-500/30';
  }
};

export default function MathematicsPage() {
  return (
    <div className="min-h-screen bg-blue-950">
      {/* Hero Section */}
      <div className="relative overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-blue-600/15 to-cyan-600/15" />
        <div className="relative max-w-7xl mx-auto px-4 py-20">
          <div className="text-center">
            <div className="inline-flex items-center px-4 py-2 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-400 mb-8">
              <SparklesIcon className="w-5 h-5 mr-2" />
              <span className="text-sm font-medium">Interactive Mathematics</span>
            </div>
            <h1 className="text-6xl md:text-7xl font-bold text-white mb-6">
              Master
              <span className="block bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
                Mathematics
              </span>
            </h1>
            <p className="text-xl text-gray-300 max-w-3xl mx-auto mb-12 leading-relaxed">
              Explore advanced mathematical concepts through stunning interactive visualizations. 
              From calculus to complex analysis, discover mathematics like never before.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link 
                href="#featured" 
                className="inline-flex items-center px-8 py-4 bg-gradient-to-r from-blue-600 to-cyan-600 text-white rounded-xl hover:from-blue-700 hover:to-cyan-700 transition-all duration-300 font-semibold shadow-lg hover:shadow-xl"
              >
                <PlayIcon className="w-5 h-5 mr-2" />
                Start Learning
              </Link>
              <Link 
                href="/animations" 
                className="inline-flex items-center px-8 py-4 bg-white/10 backdrop-blur-sm text-white rounded-xl hover:bg-white/20 transition-all duration-300 font-semibold border border-white/20"
              >
                Browse All Topics
                <ArrowRightIcon className="w-5 h-5 ml-2" />
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Featured Topics Section */}
      <div id="featured" className="max-w-7xl mx-auto px-4 py-20">
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-white mb-4">Featured Topics</h2>
          <p className="text-gray-300 text-lg max-w-2xl mx-auto">
            Dive deep into our most popular and comprehensive mathematical subjects
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8 mb-20">
          {featuredTopics.map((topic) => {
            const Icon = topic.icon;
            return (
              <Link
                key={topic.id}
                href={topic.href}
                className="group relative overflow-hidden rounded-3xl bg-gradient-to-br from-gray-800/80 to-gray-900/80 backdrop-blur-sm border border-gray-700/50 hover:border-gray-600 transition-all duration-500 hover:scale-[1.02] hover:shadow-2xl"
              >
                <div className={`absolute inset-0 bg-gradient-to-br ${topic.color} opacity-0 group-hover:opacity-5 transition-opacity duration-500`} />
                
                <div className="relative p-8">
                  <div className="flex items-start justify-between mb-6">
                    <div className={`p-4 rounded-2xl bg-gradient-to-br ${topic.color} shadow-lg`}>
                      <Icon className="h-10 w-10 text-white" />
                    </div>
                    <div className="flex flex-col items-end gap-2">
                      <span className={`px-3 py-1 rounded-full text-xs font-medium border ${getDifficultyColor(topic.difficulty)}`}>
                        {topic.difficulty}
                      </span>
                      <span className="text-sm text-gray-400">{topic.lessons} lessons</span>
                    </div>
                  </div>

                  <h3 className="text-3xl font-bold text-white mb-3">{topic.title}</h3>
                  <p className="text-gray-300 mb-2 text-lg">{topic.description}</p>
                  <p className="text-gray-400 mb-6 text-sm leading-relaxed">{topic.longDescription}</p>

                  <div className="grid grid-cols-2 gap-3 mb-6">
                    {topic.topics.map((topicItem, index) => (
                      <div key={index} className="flex items-center text-gray-300 text-sm">
                        <div className={`w-2 h-2 rounded-full mr-3 bg-gradient-to-r ${topic.color}`} />
                        <span>{topicItem}</span>
                      </div>
                    ))}
                  </div>

                  <div className={`inline-flex items-center text-transparent bg-gradient-to-r ${topic.color} bg-clip-text font-semibold group-hover:translate-x-2 transition-transform duration-300`}>
                    <span>Explore {topic.title}</span>
                    <ArrowRightIcon className="w-5 h-5 ml-2 text-blue-400" />
                  </div>
                </div>
              </Link>
            );
          })}
        </div>

        {/* Additional Topics */}
        <div className="mb-16">
          <h3 className="text-3xl font-bold text-white mb-8 text-center">More Topics</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {additionalTopics.map((topic) => {
              const Icon = topic.icon;
              return (
                <Link
                  key={topic.id}
                  href={topic.href}
                  className="group relative overflow-hidden rounded-2xl bg-gray-800/50 backdrop-blur-sm border border-gray-700/50 hover:border-gray-600 transition-all duration-300 hover:scale-105"
                >
                  <div className={`absolute inset-0 bg-gradient-to-br ${topic.color} opacity-0 group-hover:opacity-10 transition-opacity duration-300`} />
                  
                  <div className="relative p-6">
                    <div className="flex items-start justify-between mb-4">
                      <div className={`p-3 rounded-xl bg-gradient-to-br ${topic.color}`}>
                        <Icon className="h-6 w-6 text-white" />
                      </div>
                      <span className={`px-2 py-1 rounded-full text-xs font-medium border ${getDifficultyColor(topic.difficulty)}`}>
                        {topic.difficulty}
                      </span>
                    </div>

                    <h4 className="text-xl font-bold text-white mb-2">{topic.title}</h4>
                    <p className="text-gray-400 text-sm mb-4">{topic.description}</p>
                    <p className="text-gray-500 text-xs mb-4">{topic.lessons} lessons</p>

                    <div className="space-y-2">
                      {topic.topics.slice(0, 2).map((topicItem, index) => (
                        <div key={index} className="flex items-center text-gray-400 text-xs">
                          <div className={`w-1.5 h-1.5 rounded-full mr-2 bg-gradient-to-r ${topic.color}`} />
                          <span>{topicItem}</span>
                        </div>
                      ))}
                      {topic.topics.length > 2 && (
                        <div className="text-gray-500 text-xs">+{topic.topics.length - 2} more</div>
                      )}
                    </div>
                  </div>
                </Link>
              );
            })}
          </div>
        </div>

        {/* Call to Action */}
        <div className="text-center">
          <div className="relative p-12 bg-gradient-to-r from-gray-800/60 to-gray-700/60 rounded-3xl border border-gray-600/50 backdrop-blur-sm">
            <div className="absolute inset-0 bg-gradient-to-r from-blue-600/8 to-cyan-600/8 rounded-3xl" />
            <div className="relative">
              <h3 className="text-3xl font-bold text-white mb-4">Ready to Begin?</h3>
              <p className="text-gray-300 mb-8 max-w-2xl mx-auto text-lg">
                Join thousands of students mastering mathematics through interactive visualizations. 
                Start with any topic that interests you.
              </p>
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <Link 
                  href="/statistics" 
                  className="inline-flex items-center px-8 py-4 bg-gradient-to-r from-purple-600 to-pink-600 text-white rounded-xl hover:from-purple-700 hover:to-pink-700 transition-all duration-300 font-semibold shadow-lg hover:shadow-xl"
                >
                  📊 Explore Statistics
                </Link>
                <Link 
                  href="/physics" 
                  className="inline-flex items-center px-8 py-4 bg-gradient-to-r from-emerald-600 to-teal-600 text-white rounded-xl hover:from-emerald-700 hover:to-teal-700 transition-all duration-300 font-semibold shadow-lg hover:shadow-xl"
                >
                  ⚛️ Discover Physics
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}