'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { scenesApi } from '@/lib/api';
import { Scene } from '@/types';
import { 
  ChartBarIcon, 
  BeakerIcon,
  CalculatorIcon,
  ChartPieIcon,
  AcademicCapIcon,
  LightBulbIcon,
  SparklesIcon
} from '@heroicons/react/24/outline';

interface StatisticsCategory {
  id: string;
  name: string;
  description: string;
  icon: any;
  color: string;
  sceneIds: string[];
}

const statisticsCategories: StatisticsCategory[] = [
  {
    id: 'basic',
    name: 'Basic Statistics',
    description: 'Fundamental concepts of descriptive statistics',
    icon: ChartBarIcon,
    color: 'bg-blue-500',
    sceneIds: ['mean_median_mode', 'variance_std_dev', 'box_plot']
  },
  {
    id: 'distributions',
    name: 'Probability Distributions',
    description: 'Common probability distributions and their properties',
    icon: ChartBarIcon,
    color: 'bg-purple-500',
    sceneIds: ['normal_distribution', 'binomial_distribution', 'poisson_distribution', 'exponential_distribution']
  },
  {
    id: 'hypothesis',
    name: 'Hypothesis Testing',
    description: 'Statistical inference and hypothesis testing methods',
    icon: BeakerIcon,
    color: 'bg-red-500',
    sceneIds: ['hypothesis_testing_concept', 't_test', 'anova_visualization', 'chi_square_test']
  },
  {
    id: 'regression',
    name: 'Correlation & Regression',
    description: 'Relationships between variables and predictive modeling',
    icon: ChartPieIcon,
    color: 'bg-green-500',
    sceneIds: ['correlation_regression', 'multiple_regression', 'covariance_matrix', 'time_series']
  },
  {
    id: 'advanced',
    name: 'Advanced Topics',
    description: 'University-level statistical concepts and methods',
    icon: AcademicCapIcon,
    color: 'bg-indigo-500',
    sceneIds: ['bayesian_inference', 'markov_chains', 'maximum_likelihood', 'monte_carlo_methods', 'kernel_density_estimation', 'bootstrap_confidence_intervals']
  }
];

export default function StatisticsPage() {
  const [scenes, setScenes] = useState<Scene[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null);
  const [searchTerm, setSearchTerm] = useState('');
  const router = useRouter();

  useEffect(() => {
    loadScenes();
  }, []);

  const loadScenes = async () => {
    try {
      const allScenes = await scenesApi.list('math');
      // Filter for statistics scenes
      const statisticsScenes = allScenes.filter(scene => 
        statisticsCategories.some(cat => cat.sceneIds.includes(scene.id))
      );
      setScenes(statisticsScenes);
    } catch (error) {
      console.error('Failed to load scenes:', error);
    } finally {
      setLoading(false);
    }
  };

  const getScenesByCategory = (categoryId: string) => {
    const category = statisticsCategories.find(c => c.id === categoryId);
    if (!category) return [];
    
    return scenes.filter(scene => category.sceneIds.includes(scene.id));
  };

  const filteredScenes = selectedCategory
    ? getScenesByCategory(selectedCategory)
    : scenes;

  const searchFilteredScenes = filteredScenes.filter(scene =>
    scene.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    scene.description.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const handleSceneClick = (sceneId: string) => {
    router.push(`/scene/${sceneId}`);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-900 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      {/* Header */}
      <div className="bg-gray-800 border-b border-gray-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex items-center space-x-4 mb-4">
            <CalculatorIcon className="h-10 w-10 text-blue-500" />
            <h1 className="text-4xl font-bold">Statistics & Probability Engine</h1>
          </div>
          <p className="text-gray-400 text-lg">
            Interactive visualizations for statistical concepts from basic to advanced university level
          </p>
        </div>
      </div>

      {/* Search Bar */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        <div className="relative">
          <input
            type="text"
            placeholder="Search statistics animations..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full px-4 py-3 bg-gray-800 border border-gray-700 rounded-lg focus:outline-none focus:border-blue-500 transition-colors"
          />
          <svg
            className="absolute right-3 top-3.5 h-5 w-5 text-gray-400"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
            />
          </svg>
        </div>
      </div>

      {/* Category Filter */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pb-6">
        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => setSelectedCategory(null)}
            className={`px-4 py-2 rounded-lg transition-colors ${
              selectedCategory === null
                ? 'bg-blue-600 text-white'
                : 'bg-gray-800 text-gray-400 hover:bg-gray-700'
            }`}
          >
            All Topics
          </button>
          {statisticsCategories.map((category) => {
            const Icon = category.icon;
            return (
              <button
                key={category.id}
                onClick={() => setSelectedCategory(category.id)}
                className={`px-4 py-2 rounded-lg transition-colors flex items-center space-x-2 ${
                  selectedCategory === category.id
                    ? `${category.color} text-white`
                    : 'bg-gray-800 text-gray-400 hover:bg-gray-700'
                }`}
              >
                <Icon className="h-4 w-4" />
                <span>{category.name}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Categories Grid */}
      {!selectedCategory && (
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <h2 className="text-2xl font-bold mb-6">Browse by Category</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {statisticsCategories.map((category) => {
              const Icon = category.icon;
              const categoryScenes = getScenesByCategory(category.id);
              
              return (
                <div
                  key={category.id}
                  onClick={() => setSelectedCategory(category.id)}
                  className="bg-gray-800 rounded-lg p-6 cursor-pointer hover:bg-gray-750 transition-colors border border-gray-700 hover:border-gray-600"
                >
                  <div className={`${category.color} w-12 h-12 rounded-lg flex items-center justify-center mb-4`}>
                    <Icon className="h-6 w-6 text-white" />
                  </div>
                  <h3 className="text-xl font-semibold mb-2">{category.name}</h3>
                  <p className="text-gray-400 text-sm mb-4">{category.description}</p>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-gray-500">
                      {categoryScenes.length} animations
                    </span>
                    <SparklesIcon className="h-5 w-5 text-gray-600" />
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* Scenes Grid */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {selectedCategory && (
          <div className="mb-6">
            <h2 className="text-2xl font-bold">
              {statisticsCategories.find(c => c.id === selectedCategory)?.name}
            </h2>
            <p className="text-gray-400 mt-2">
              {statisticsCategories.find(c => c.id === selectedCategory)?.description}
            </p>
          </div>
        )}

        {searchFilteredScenes.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-400">No animations found matching your criteria.</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {searchFilteredScenes.map((scene) => {
              // Find which category this scene belongs to
              const category = statisticsCategories.find(cat => 
                cat.sceneIds.includes(scene.id)
              );
              
              return (
                <div
                  key={scene.id}
                  onClick={() => handleSceneClick(scene.id)}
                  className="bg-gray-800 rounded-lg p-6 cursor-pointer hover:bg-gray-750 transition-all hover:scale-105 border border-gray-700 hover:border-blue-500"
                >
                  <div className="flex items-start justify-between mb-4">
                    <h3 className="text-lg font-semibold flex-1">{scene.name}</h3>
                    {category && (
                      <div className={`${category.color} w-8 h-8 rounded-full flex items-center justify-center ml-2`}>
                        <LightBulbIcon className="h-4 w-4 text-white" />
                      </div>
                    )}
                  </div>
                  <p className="text-gray-400 text-sm mb-4 line-clamp-2">
                    {scene.description}
                  </p>
                  <div className="flex items-center justify-between">
                    <span className="text-xs text-gray-500">
                      {scene.parameters.length} parameters
                    </span>
                    <span className="text-xs bg-gray-700 px-2 py-1 rounded">
                      {category?.name}
                    </span>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>

      {/* Educational Note */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="bg-blue-900 bg-opacity-20 border border-blue-800 rounded-lg p-6">
          <div className="flex items-start space-x-4">
            <AcademicCapIcon className="h-8 w-8 text-blue-400 flex-shrink-0" />
            <div>
              <h3 className="text-lg font-semibold text-blue-300 mb-2">
                Educational Resource
              </h3>
              <p className="text-gray-300">
                These interactive visualizations are designed to help students understand statistical concepts 
                through dynamic animations. Each animation includes adjustable parameters to explore how 
                different values affect the outcomes, making abstract concepts more tangible and easier to grasp.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}