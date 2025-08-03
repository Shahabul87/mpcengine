'use client';

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { scenesApi } from '@/lib/api';
import SceneSelector from '@/components/SceneSelector';
import AnimationViewer from '@/components/AnimationViewer';
import ParameterControls from '@/components/ParameterControls';
import { useAnimationStore } from '@/store/animationStore';

interface AnimationStudioProps {
  onBack: () => void;
}

export default function AnimationStudio({ onBack }: AnimationStudioProps) {
  const [selectedSubject, setSelectedSubject] = useState<string>('math');
  const selectedScene = useAnimationStore(state => state.selectedScene);

  const { data: subjects } = useQuery({
    queryKey: ['subjects'],
    queryFn: scenesApi.listSubjects,
  });

  const { data: scenes } = useQuery({
    queryKey: ['scenes', selectedSubject],
    queryFn: () => scenesApi.list(selectedSubject),
  });

  return (
    <div className="min-h-screen bg-gray-900">
      {/* Header */}
      <header className="bg-gray-800/50 backdrop-blur-sm border-b border-gray-700 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-4">
              <button
                onClick={onBack}
                className="text-gray-400 hover:text-white transition-colors"
              >
                ← Back
              </button>
              <h1 className="text-xl font-bold text-white">Animation Studio</h1>
            </div>
            <nav className="flex space-x-2">
              {subjects?.map(subject => (
                <button
                  key={subject}
                  onClick={() => setSelectedSubject(subject)}
                  className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                    selectedSubject === subject
                      ? 'bg-gradient-to-r from-blue-500 to-purple-600 text-white shadow-lg'
                      : 'text-gray-300 hover:text-white hover:bg-gray-700'
                  }`}
                >
                  {subject.charAt(0).toUpperCase() + subject.slice(1)}
                </button>
              ))}
            </nav>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          {/* Scene Selector - Left Sidebar */}
          <div className="lg:col-span-1">
            <div className="bg-gray-800 rounded-xl shadow-xl overflow-hidden">
              <div className="bg-gradient-to-r from-blue-600 to-purple-600 p-4">
                <h2 className="text-lg font-semibold text-white">Select Animation</h2>
              </div>
              <div className="p-4 max-h-[calc(100vh-200px)] overflow-y-auto">
                <SceneSelector scenes={scenes || []} />
              </div>
            </div>
          </div>

          {/* Main Content Area */}
          <div className="lg:col-span-3 space-y-6">
            {selectedScene ? (
              <>
                {/* Animation Viewer */}
                <div className="bg-gray-800 rounded-xl shadow-xl overflow-hidden">
                  <div className="bg-gradient-to-r from-blue-600 to-purple-600 p-4">
                    <h2 className="text-xl font-semibold text-white">{selectedScene.name}</h2>
                    <p className="text-white/80 text-sm mt-1">{selectedScene.description}</p>
                  </div>
                  <div className="p-6">
                    <AnimationViewer />
                  </div>
                </div>

                {/* Parameter Controls */}
                <div className="bg-gray-800 rounded-xl shadow-xl overflow-hidden">
                  <div className="bg-gradient-to-r from-purple-600 to-pink-600 p-4">
                    <h3 className="text-lg font-semibold text-white">Animation Parameters</h3>
                  </div>
                  <div className="p-6">
                    <ParameterControls />
                  </div>
                </div>
              </>
            ) : (
              <div className="bg-gray-800 rounded-xl shadow-xl p-12 text-center">
                <div className="text-6xl mb-4">🎬</div>
                <h3 className="text-2xl font-semibold text-white mb-2">Welcome to Animation Studio</h3>
                <p className="text-gray-400">Select an animation from the left to get started</p>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}