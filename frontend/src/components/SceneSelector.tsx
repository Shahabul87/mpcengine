'use client';

import { Scene } from '@/lib/api';
import { useAnimationStore } from '@/store/animationStore';

interface SceneSelectorProps {
  scenes: Scene[];
}

export default function SceneSelector({ scenes }: SceneSelectorProps) {
  const { selectedScene, setSelectedScene } = useAnimationStore();

  return (
    <div className="space-y-2">
      {scenes.map((scene) => (
        <button
          key={scene.id}
          onClick={() => setSelectedScene(scene)}
          className={`w-full text-left p-4 rounded-lg transition-all duration-200 ${
            selectedScene?.id === scene.id
              ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg transform scale-[1.02]'
              : 'bg-gray-700 hover:bg-gray-600 text-gray-200 hover:shadow-md'
          }`}
        >
          <h3 className="font-medium text-sm">{scene.name}</h3>
          <p className={`text-xs mt-1 line-clamp-2 ${
            selectedScene?.id === scene.id ? 'text-white/80' : 'text-gray-400'
          }`}>
            {scene.description}
          </p>
        </button>
      ))}
      {scenes.length === 0 && (
        <p className="text-gray-500 text-center py-8">No animations available</p>
      )}
    </div>
  );
}