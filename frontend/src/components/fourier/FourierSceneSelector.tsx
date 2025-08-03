'use client';

import { Scene } from '@/types';

interface FourierSceneSelectorProps {
  scenes: Scene[];
  selectedScene: Scene | null;
  onSceneChange: (scene: Scene) => void;
}

export function FourierSceneSelector({ 
  scenes, 
  selectedScene, 
  onSceneChange 
}: FourierSceneSelectorProps) {
  
  const getSceneIcon = (sceneId: string) => {
    if (sceneId.includes('square')) return '⬛';
    if (sceneId.includes('sawtooth')) return '🔺';
    if (sceneId.includes('transform_demo')) return '📡';
    if (sceneId.includes('epicycles')) return '🌀';
    if (sceneId.includes('synthesis')) return '🎵';
    if (sceneId.includes('pairs')) return '🔄';
    return '🌊';
  };

  const getSceneCategory = (sceneId: string) => {
    if (sceneId.includes('series')) return 'Fourier Series';
    if (sceneId.includes('transform')) return 'Fourier Transform';
    if (sceneId.includes('epicycles')) return 'Interactive';
    if (sceneId.includes('synthesis')) return 'Interactive';
    return 'General';
  };

  const getDifficultyLevel = (scene: Scene) => {
    const paramCount = scene.parameters.length;
    if (paramCount <= 3) return { level: 'Beginner', color: 'text-green-400', dots: '●○○' };
    if (paramCount <= 5) return { level: 'Intermediate', color: 'text-yellow-400', dots: '●●○' };
    return { level: 'Advanced', color: 'text-red-400', dots: '●●●' };
  };

  // Group scenes by category
  const groupedScenes = scenes.reduce((acc, scene) => {
    const category = getSceneCategory(scene.id);
    if (!acc[category]) acc[category] = [];
    acc[category].push(scene);
    return acc;
  }, {} as Record<string, Scene[]>);

  return (
    <div className="space-y-4">
      {Object.entries(groupedScenes).map(([category, categoryScenes]) => (
        <div key={category}>
          <h3 className="text-white font-semibold mb-3 text-sm uppercase tracking-wide">
            {category}
          </h3>
          <div className="space-y-2">
            {categoryScenes.map((scene) => {
              const isSelected = selectedScene?.id === scene.id;
              const difficulty = getDifficultyLevel(scene);
              
              return (
                <button
                  key={scene.id}
                  onClick={() => onSceneChange(scene)}
                  className={`w-full text-left p-4 rounded-lg border transition-all duration-200 ${
                    isSelected
                      ? 'bg-blue-600/20 border-blue-500 shadow-lg shadow-blue-500/20'
                      : 'bg-white/5 border-white/10 hover:bg-white/10 hover:border-white/20'
                  }`}
                >
                  <div className="flex items-start justify-between">
                    <div className="flex items-start space-x-3">
                      <div className="text-2xl mt-1">
                        {getSceneIcon(scene.id)}
                      </div>
                      <div className="flex-1">
                        <h4 className="text-white font-medium text-sm leading-tight">
                          {scene.name}
                        </h4>
                        <p className="text-gray-300 text-xs mt-1 line-clamp-2">
                          {scene.description}
                        </p>
                        <div className="flex items-center mt-2 space-x-3">
                          <span className={`text-xs ${difficulty.color} font-medium`}>
                            {difficulty.level}
                          </span>
                          <span className="text-gray-400 text-xs">
                            {difficulty.dots}
                          </span>
                          <span className="text-gray-400 text-xs">
                            {scene.parameters.length} params
                          </span>
                        </div>
                      </div>
                    </div>
                    {isSelected && (
                      <div className="text-blue-400 ml-2">
                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                        </svg>
                      </div>
                    )}
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      ))}

      {/* Scene Statistics */}
      <div className="bg-black/20 rounded-lg p-4 mt-6">
        <h3 className="text-white font-semibold mb-3 text-sm">📊 Collection Stats</h3>
        <div className="grid grid-cols-2 gap-3 text-xs">
          <div className="text-center">
            <div className="text-blue-300 font-bold text-lg">{scenes.length}</div>
            <div className="text-gray-400">Total Scenes</div>
          </div>
          <div className="text-center">
            <div className="text-purple-300 font-bold text-lg">
              {Object.keys(groupedScenes).length}
            </div>
            <div className="text-gray-400">Categories</div>
          </div>
        </div>
      </div>

      {/* Quick Tips */}
      <div className="bg-gradient-to-r from-blue-600/20 to-purple-600/20 rounded-lg p-4 border border-blue-500/20">
        <h3 className="text-white font-semibold mb-2 text-sm flex items-center gap-2">
          💡 Quick Tips
        </h3>
        <ul className="text-xs text-gray-300 space-y-1">
          <li>• Start with Fourier Series for basic concepts</li>
          <li>• Use Quick Preview for rapid iteration</li>
          <li>• Epicycles show visual intuition</li>
          <li>• Adjust frequency to see harmonic effects</li>
        </ul>
      </div>
    </div>
  );
}