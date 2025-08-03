'use client';

import { useState, useEffect } from 'react';
import './fourier.css';
import { FourierEngine } from '@/components/engines/FourierEngine';
import { FourierSceneSelector } from '@/components/fourier/FourierSceneSelector';
import { FourierControlPanel } from '@/components/fourier/FourierControlPanel';
import { InteractiveParameterPanel } from '@/components/fourier/InteractiveParameterPanel';
import VideoPlayer from '@/components/VideoPlayer';
import { scenesApi, fourierApi } from '@/lib/api';
import { Scene } from '@/types';

export default function FourierPage() {
  const [selectedScene, setSelectedScene] = useState<Scene | null>(null);
  const [parameters, setParameters] = useState<Record<string, any>>({});
  const [isLoading, setIsLoading] = useState(true);
  const [fourierScenes, setFourierScenes] = useState<Scene[]>([]);
  const [interactiveScenes, setInteractiveScenes] = useState<Scene[]>([]);
  const [currentVideo, setCurrentVideo] = useState<string | null>(null);
  const [isRendering, setIsRendering] = useState(false);
  const [useInteractiveMode, setUseInteractiveMode] = useState(false); // Default to traditional mode

  // Load Fourier scenes on mount
  useEffect(() => {
    const loadFourierScenes = async () => {
      try {
        const allScenes = await scenesApi.list('math');
        
        // Filter Fourier-related scenes
        const fourier = allScenes.filter(scene => 
          scene.id.includes('fourier') || scene.name.toLowerCase().includes('fourier')
        );
        
        // Separate interactive and traditional scenes
        const interactive = fourier.filter(scene => 
          scene.id.includes('interactive') || 
          scene.id.includes('spectrum') || 
          scene.id.includes('pairs_interactive')
        );
        
        const traditional = fourier.filter(scene => 
          !scene.id.includes('interactive') && 
          !scene.id.includes('spectrum') && 
          !scene.id.includes('pairs_interactive')
        );

        setFourierScenes(traditional);
        setInteractiveScenes(interactive);
        
        // Select first available scene
        if (traditional.length > 0) {
          const firstScene = traditional[0];
          setSelectedScene(firstScene);
          setUseInteractiveMode(false); // Start with classic mode
          
          // Initialize parameters with defaults
          const defaultParams: Record<string, any> = {};
          firstScene.parameters.forEach(param => {
            defaultParams[param.name] = param.default;
          });
          setParameters(defaultParams);
        }
      } catch (error) {
        console.error('Failed to load Fourier scenes:', error);
      } finally {
        setIsLoading(false);
      }
    };

    loadFourierScenes();
  }, []);

  const handleSceneChange = (scene: Scene) => {
    setSelectedScene(scene);
    setCurrentVideo(null);
    
    // Reset parameters to defaults
    const defaultParams: Record<string, any> = {};
    scene.parameters.forEach(param => {
      defaultParams[param.name] = param.default;
    });
    setParameters(defaultParams);
  };

  const handleParameterChange = (name: string, value: any) => {
    setParameters(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleRender = async (params?: any, quality: string = 'medium_quality', preview: boolean = false) => {
    if (!selectedScene) return;

    setIsRendering(true);
    setCurrentVideo(null);

    try {
      // Use provided params or fall back to current parameters
      const renderParams = params || parameters;
      
      const result = await fourierApi.render({
        scene_id: selectedScene.id,
        parameters: renderParams,
        quality,
        preview
      });

      if (result.video_url) {
        // Validate the URL format
        try {
          new URL(result.video_url, window.location.origin);
          setCurrentVideo(result.video_url);
        } catch (urlError) {
          console.error('Invalid video URL:', result.video_url, urlError);
          throw new Error('Invalid video URL received from server');
        }
      } else {
        throw new Error('No video URL received from server');
      }
    } catch (error) {
      console.error('Rendering failed:', error);
      alert('Rendering failed: ' + (error as Error).message);
    } finally {
      setIsRendering(false);
    }
  };

  // Wrapper for FourierControlPanel that expects (quality, preview) signature
  const handleControlPanelRender = (quality?: string, preview?: boolean) => {
    handleRender(undefined, quality || 'medium_quality', preview || false);
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-indigo-900 via-purple-900 to-pink-900 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-white mx-auto mb-4"></div>
          <p className="text-white text-xl">Loading Fourier Engine...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-900 via-purple-900 to-pink-900">
      {/* Header */}
      <header className="bg-black/20 backdrop-blur-sm border-b border-white/10">
        <div className="container mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-white mb-2">
                🌊 Fourier Analysis Studio
              </h1>
              <p className="text-blue-200">
                Interactive Fourier Series & Transform Visualizations
              </p>
            </div>
            <div className="flex items-center space-x-4">
              {/* Mode Toggle */}
              <div className="flex items-center space-x-2 bg-white/10 rounded-lg p-2">
                <button
                  onClick={() => {
                    setUseInteractiveMode(true);
                    if (interactiveScenes.length > 0) {
                      handleSceneChange(interactiveScenes[0]);
                    } else if (fourierScenes.length > 0) {
                      // Use traditional scene with interactive controls
                      handleSceneChange(fourierScenes[0]);
                    }
                  }}
                  disabled={fourierScenes.length === 0 && interactiveScenes.length === 0}
                  className={`px-3 py-1 rounded text-sm transition-colors ${
                    useInteractiveMode 
                      ? 'bg-blue-600 text-white' 
                      : 'text-gray-300 hover:text-white'
                  }`}
                >
                  🎛️ Interactive {interactiveScenes.length === 0 && '(Demo)'}
                </button>
                <button
                  onClick={() => {
                    setUseInteractiveMode(false);
                    if (fourierScenes.length > 0) {
                      handleSceneChange(fourierScenes[0]);
                    }
                  }}
                  className={`px-3 py-1 rounded text-sm transition-colors ${
                    !useInteractiveMode 
                      ? 'bg-blue-600 text-white' 
                      : 'text-gray-300 hover:text-white'
                  }`}
                >
                  📚 Classic
                </button>
              </div>
              <div className="bg-white/10 rounded-lg px-4 py-2">
                <span className="text-white font-semibold">
                  {fourierScenes.length} Visualizations
                </span>
              </div>
            </div>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Scene Selection Panel */}
          <div className="lg:col-span-1">
            <div className="bg-white/10 backdrop-blur-sm rounded-xl p-6 border border-white/20">
              <h2 className="text-xl font-semibold text-white mb-4">
                📊 Select Visualization
              </h2>
              <FourierSceneSelector
                scenes={fourierScenes}
                selectedScene={selectedScene}
                onSceneChange={handleSceneChange}
              />
            </div>

            {/* Parameter Controls */}
            {selectedScene && (
              <div className="bg-white/10 backdrop-blur-sm rounded-xl p-6 border border-white/20 mt-6">
                <h2 className="text-xl font-semibold text-white mb-4">
                  🎛️ {useInteractiveMode ? 'Interactive Controls' : 'Parameters'}
                </h2>
                {useInteractiveMode ? (
                  <InteractiveParameterPanel
                    onRender={handleRender}
                    isRendering={isRendering}
                    autoUpdate={true}
                  />
                ) : (
                  <FourierControlPanel
                    scene={selectedScene}
                    parameters={parameters}
                    onParameterChange={handleParameterChange}
                    onRender={handleControlPanelRender}
                    isRendering={isRendering}
                  />
                )}
              </div>
            )}
          </div>

          {/* Main Visualization Area */}
          <div className="lg:col-span-2">
            <div className="bg-white/10 backdrop-blur-sm rounded-xl p-6 border border-white/20">
              {selectedScene ? (
                <div>
                  <div className="flex items-center justify-between mb-6">
                    <div>
                      <h2 className="text-2xl font-semibold text-white">
                        {selectedScene.name}
                      </h2>
                      <p className="text-blue-200 mt-1">
                        {selectedScene.description}
                      </p>
                    </div>
                    <div className="flex space-x-2">
                      <button
                        onClick={() => handleRender(undefined, 'low_quality', true)}
                        disabled={isRendering}
                        className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white px-4 py-2 rounded-lg transition-colors"
                      >
                        {isRendering ? '⏳ Rendering...' : '⚡ Quick Preview'}
                      </button>
                      <button
                        onClick={() => handleRender(undefined, 'medium_quality', false)}
                        disabled={isRendering}
                        className="bg-purple-600 hover:bg-purple-700 disabled:bg-gray-600 text-white px-4 py-2 rounded-lg transition-colors"
                      >
                        {isRendering ? '⏳ Rendering...' : '🎬 Render HD'}
                      </button>
                    </div>
                  </div>

                  {/* Video Player */}
                  <div className="bg-black rounded-lg overflow-hidden">
                    {currentVideo ? (
                      <VideoPlayer
                        src={currentVideo}
                      />
                    ) : (
                      <div className="aspect-video flex items-center justify-center bg-gray-900">
                        <div className="text-center text-gray-400">
                          <div className="text-6xl mb-4">🌊</div>
                          <p className="text-xl mb-2">Fourier Visualization Ready</p>
                          <p className="text-sm">
                            Adjust parameters and click render to see the animation
                          </p>
                        </div>
                      </div>
                    )}
                  </div>

                  {/* Scene Information */}
                  <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div className="bg-black/20 rounded-lg p-4">
                      <h3 className="text-white font-semibold mb-2">📋 Scene Info</h3>
                      <div className="text-sm text-gray-300 space-y-1">
                        <p><span className="text-blue-300">ID:</span> {selectedScene.id}</p>
                        <p><span className="text-blue-300">Subject:</span> {selectedScene.subject}</p>
                        <p><span className="text-blue-300">Parameters:</span> {selectedScene.parameters.length}</p>
                      </div>
                    </div>
                    <div className="bg-black/20 rounded-lg p-4">
                      <h3 className="text-white font-semibold mb-2">⚙️ Current Settings</h3>
                      <div className="text-sm text-gray-300 space-y-1 max-h-20 overflow-y-auto">
                        {Object.entries(parameters).map(([key, value]) => (
                          <p key={key}>
                            <span className="text-green-300">{key}:</span> {String(value)}
                          </p>
                        ))}
                      </div>
                    </div>
                  </div>
                </div>
              ) : (
                <div className="text-center text-gray-400 py-16">
                  <div className="text-6xl mb-4">🔍</div>
                  <p className="text-xl">Select a Fourier visualization to get started</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Educational Footer */}
      <footer className="bg-black/20 backdrop-blur-sm border-t border-white/10 mt-16">
        <div className="container mx-auto px-6 py-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <h3 className="text-white font-semibold mb-3">🔢 Fourier Series</h3>
              <p className="text-gray-300 text-sm">
                Decompose periodic functions into sine and cosine components. 
                Explore how harmonic frequencies combine to create complex waveforms.
              </p>
            </div>
            <div>
              <h3 className="text-white font-semibold mb-3">📡 Fourier Transform</h3>
              <p className="text-gray-300 text-sm">
                Analyze signals in frequency domain. See how time-domain signals 
                reveal their frequency components through mathematical transformation.
              </p>
            </div>
            <div>
              <h3 className="text-white font-semibold mb-3">🎯 Interactive Learning</h3>
              <p className="text-gray-300 text-sm">
                Adjust parameters in real-time to understand how frequency, amplitude, 
                and phase affect waveforms and their Fourier representations.
              </p>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}