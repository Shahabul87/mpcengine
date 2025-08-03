'use client';

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { scenesApi } from '@/lib/api';
import SceneCard from '@/components/SceneCard';
import LoadingSpinner from '@/components/LoadingSpinner';
import { Scene } from '@/types';
import { 
  BeakerIcon, 
  SparklesIcon, 
  CloudIcon,
  CubeIcon,
  CircleStackIcon,
  ArrowsRightLeftIcon,
  AdjustmentsHorizontalIcon 
} from '@heroicons/react/24/outline';

const chemistryCategories = [
  { 
    id: 'atomic_structure', 
    name: 'Atomic Structure', 
    icon: SparklesIcon,
    description: 'Orbitals, quantum mechanics, and electron configuration'
  },
  { 
    id: 'periodic_table', 
    name: 'Periodic Table', 
    icon: CircleStackIcon,
    description: 'Elements, properties, and periodic trends'
  },
  { 
    id: 'chemical_bonding', 
    name: 'Chemical Bonding', 
    icon: CubeIcon,
    description: 'Ionic, covalent, metallic bonds and hybridization'
  },
  { 
    id: 'molecular_geometry', 
    name: 'Molecular Geometry', 
    icon: AdjustmentsHorizontalIcon,
    description: 'VSEPR theory, polarity, and intermolecular forces'
  },
  { 
    id: 'chemical_reactions', 
    name: 'Chemical Reactions', 
    icon: ArrowsRightLeftIcon,
    description: 'Reaction types, stoichiometry, and redox'
  },
  { 
    id: 'gas_laws', 
    name: 'Gas Laws', 
    icon: CloudIcon,
    description: 'Kinetic theory, ideal gases, and gas behavior'
  },
];

export default function ChemistryPage() {
  const [selectedCategory, setSelectedCategory] = useState<string>('all');
  const [searchTerm, setSearchTerm] = useState('');

  const { data: scenes, isLoading, error } = useQuery({
    queryKey: ['scenes', 'chemistry'],
    queryFn: () => scenesApi.list('chemistry'),
  });

  const getCategoryForScene = (sceneId: string): string => {
    const categoryMap: { [key: string]: string } = {
      'electron_orbital_visualization': 'atomic_structure',
      'bohr_model': 'atomic_structure',
      'quantum_numbers': 'atomic_structure',
      'periodic_table_interactive': 'periodic_table',
      'periodic_trends': 'periodic_table',
      'element_properties': 'periodic_table',
      'ionic_bonding': 'chemical_bonding',
      'covalent_bonding': 'chemical_bonding',
      'metallic_bonding': 'chemical_bonding',
      'hybridization_visualization': 'chemical_bonding',
      'vsepr_theory': 'molecular_geometry',
      'molecular_polarity': 'molecular_geometry',
      'intermolecular_forces': 'molecular_geometry',
      'chemical_reaction_animation': 'chemical_reactions',
      'stoichiometry_calculations': 'chemical_reactions',
      'redox_reactions': 'chemical_reactions',
      'kinetic_molecular_theory': 'gas_laws',
      'ideal_gas_law': 'gas_laws',
      'graham_law_diffusion': 'gas_laws',
      'dalton_law_partial_pressures': 'gas_laws',
      'real_gas_deviation': 'gas_laws',
    };
    
    return categoryMap[sceneId] || 'other';
  };

  const filteredScenes = scenes?.filter((scene: Scene) => {
    const matchesCategory = selectedCategory === 'all' || getCategoryForScene(scene.id) === selectedCategory;
    const matchesSearch = scene.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         scene.description.toLowerCase().includes(searchTerm.toLowerCase());
    return matchesCategory && matchesSearch;
  }) || [];

  if (error) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <BeakerIcon className="h-12 w-12 text-red-500 mx-auto mb-4" />
          <p className="text-red-600">Error loading chemistry scenes</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-purple-600 to-indigo-600 text-white">
        <div className="container mx-auto px-4 py-16">
          <div className="max-w-4xl mx-auto text-center">
            <BeakerIcon className="h-16 w-16 mx-auto mb-4" />
            <h1 className="text-4xl font-bold mb-4">Chemistry Animations</h1>
            <p className="text-xl opacity-90">
              Explore interactive visualizations covering atomic structure, chemical bonding, 
              reactions, and more. From high school to university level chemistry.
            </p>
          </div>
        </div>
      </div>

      {/* Search and Filters */}
      <div className="container mx-auto px-4 py-8">
        <div className="max-w-6xl mx-auto">
          {/* Search Bar */}
          <div className="mb-8">
            <input
              type="text"
              placeholder="Search chemistry animations..."
              className="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-purple-500 focus:border-transparent"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>

          {/* Category Filter */}
          <div className="mb-8">
            <div className="flex flex-wrap gap-2">
              <button
                onClick={() => setSelectedCategory('all')}
                className={`px-4 py-2 rounded-full transition-colors ${
                  selectedCategory === 'all'
                    ? 'bg-purple-600 text-white'
                    : 'bg-white text-gray-700 hover:bg-gray-100 border border-gray-300'
                }`}
              >
                All Topics
              </button>
              {chemistryCategories.map((category) => {
                const Icon = category.icon;
                return (
                  <button
                    key={category.id}
                    onClick={() => setSelectedCategory(category.id)}
                    className={`px-4 py-2 rounded-full transition-colors flex items-center gap-2 ${
                      selectedCategory === category.id
                        ? 'bg-purple-600 text-white'
                        : 'bg-white text-gray-700 hover:bg-gray-100 border border-gray-300'
                    }`}
                  >
                    <Icon className="h-4 w-4" />
                    {category.name}
                  </button>
                );
              })}
            </div>
          </div>

          {/* Category Descriptions */}
          {selectedCategory !== 'all' && (
            <div className="mb-8 p-4 bg-purple-50 rounded-lg border border-purple-200">
              <div className="flex items-start gap-3">
                {(() => {
                  const category = chemistryCategories.find(c => c.id === selectedCategory);
                  const Icon = category?.icon || BeakerIcon;
                  return (
                    <>
                      <Icon className="h-6 w-6 text-purple-600 mt-0.5" />
                      <div>
                        <h3 className="font-semibold text-purple-900">{category?.name}</h3>
                        <p className="text-purple-700">{category?.description}</p>
                      </div>
                    </>
                  );
                })()}
              </div>
            </div>
          )}

          {/* Loading State */}
          {isLoading && (
            <div className="flex justify-center py-12">
              <LoadingSpinner />
            </div>
          )}

          {/* Scenes Grid */}
          {!isLoading && (
            <>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
                {filteredScenes.map((scene: Scene) => (
                  <SceneCard key={scene.id} scene={scene} />
                ))}
              </div>

              {/* No Results */}
              {filteredScenes.length === 0 && (
                <div className="text-center py-12">
                  <BeakerIcon className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                  <p className="text-gray-600">No chemistry animations found matching your criteria.</p>
                </div>
              )}
            </>
          )}

          {/* Educational Note */}
          <div className="mt-12 p-6 bg-blue-50 rounded-lg border border-blue-200">
            <h3 className="font-semibold text-blue-900 mb-2">Educational Coverage</h3>
            <p className="text-blue-800">
              Our chemistry animations cover topics from high school (basic atomic structure, simple reactions) 
              through university level (quantum mechanics, molecular orbital theory, advanced thermodynamics). 
              Each animation includes adjustable parameters to explore concepts in depth.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}