'use client';

import { Scene } from '@/lib/api';
import { useAnimationStore } from '@/store/animationStore';
import { motion } from 'framer-motion';

interface PhysicsSceneSelectorProps {
  scenes: Scene[];
}

export default function PhysicsSceneSelector({ scenes }: PhysicsSceneSelectorProps) {
  const { selectedScene, setSelectedScene } = useAnimationStore();

  // Group scenes by category
  const categorizedScenes = scenes.reduce((acc, scene) => {
    let category = 'Other';
    
    if (scene.id.includes('projectile') || scene.id.includes('pendulum') || 
        scene.id.includes('collision') || scene.id.includes('spring')) {
      category = 'Mechanics';
    } else if (scene.id.includes('wave') || scene.id.includes('interference')) {
      category = 'Waves & Oscillations';
    } else if (scene.id.includes('electric') || scene.id.includes('magnetic')) {
      category = 'Electromagnetics';
    } else if (scene.id.includes('gas') || scene.id.includes('thermal')) {
      category = 'Thermodynamics';
    } else if (scene.id.includes('ray') || scene.id.includes('optics')) {
      category = 'Optics';
    }

    if (!acc[category]) acc[category] = [];
    acc[category].push(scene);
    return acc;
  }, {} as Record<string, Scene[]>);

  const categoryIcons: Record<string, string> = {
    'Mechanics': '⚙️',
    'Waves & Oscillations': '🌊',
    'Electromagnetics': '⚡',
    'Thermodynamics': '🔥',
    'Optics': '🔍',
    'Other': '🔬'
  };

  return (
    <div className="space-y-6 max-h-[70vh] overflow-y-auto pr-2 custom-scrollbar">
      {Object.entries(categorizedScenes).map(([category, categoryScenes]) => (
        <div key={category}>
          <h3 className="text-sm font-semibold text-gray-400 uppercase tracking-wider mb-3 flex items-center">
            <span className="mr-2">{categoryIcons[category]}</span>
            {category}
          </h3>
          <div className="space-y-2">
            {categoryScenes.map((scene) => (
              <motion.button
                key={scene.id}
                onClick={() => setSelectedScene(scene)}
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                className={`w-full text-left p-4 rounded-lg transition-all duration-200 ${
                  selectedScene?.id === scene.id
                    ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg transform scale-[1.02]'
                    : 'bg-gray-700 hover:bg-gray-600 text-gray-200 hover:shadow-md'
                }`}
              >
                <h4 className="font-medium text-sm mb-1">{scene.name}</h4>
                <p className={`text-xs line-clamp-2 ${
                  selectedScene?.id === scene.id ? 'text-white/80' : 'text-gray-400'
                }`}>
                  {scene.description}
                </p>
                
                {/* Show parameter count */}
                <div className="mt-2 flex items-center space-x-2">
                  <span className={`text-xs px-2 py-1 rounded ${
                    selectedScene?.id === scene.id 
                      ? 'bg-white/20 text-white' 
                      : 'bg-gray-800 text-gray-400'
                  }`}>
                    {scene.parameters.length} parameters
                  </span>
                  
                  {/* Difficulty indicator */}
                  <span className={`text-xs px-2 py-1 rounded ${
                    selectedScene?.id === scene.id 
                      ? 'bg-white/20 text-white' 
                      : 'bg-gray-800 text-gray-400'
                  }`}>
                    {getSceneDifficulty(scene.id)}
                  </span>
                </div>
              </motion.button>
            ))}
          </div>
        </div>
      ))}
      
      {scenes.length === 0 && (
        <div className="text-center py-8">
          <p className="text-gray-500">No physics simulations available</p>
        </div>
      )}
    </div>
  );
}

// Helper function to determine scene difficulty
function getSceneDifficulty(sceneId: string): string {
  const difficultyMap: Record<string, string> = {
    'projectile_motion': '🟢 Basic',
    'simple_pendulum': '🟢 Basic',
    'wave_interference': '🟡 Intermediate',
    'electric_field': '🟡 Intermediate',
    'ideal_gas': '🟡 Intermediate',
    'ray_optics': '🔴 Advanced'
  };
  
  return difficultyMap[sceneId] || '🟢 Basic';
}