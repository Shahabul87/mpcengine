'use client';

import { useEffect, useRef, useState } from 'react';
import { useAnimationStore } from '@/store/animationStore';
import { animationsApi } from '@/lib/api';
import { useMutation } from '@tanstack/react-query';
import VideoPlayer from './VideoPlayer';

export default function AnimationViewer() {
  const {
    selectedScene,
    parameters,
    currentAnimation,
    setCurrentAnimation,
    isRendering,
    setIsRendering,
    quality,
  } = useAnimationStore();

  const [isPolling, setIsPolling] = useState(false);

  const renderMutation = useMutation({
    mutationFn: animationsApi.create,
    onSuccess: (data) => {
      setIsRendering(true);
      setIsPolling(true);
      pollAnimationStatus(data.id);
    },
    onError: (error) => {
      console.error('Failed to create animation:', error);
      setIsRendering(false);
    },
  });

  const pollAnimationStatus = async (animationId: string) => {
    try {
      const status = await animationsApi.getStatus(animationId);
      setCurrentAnimation(status);

      if (status.status === 'pending' || status.status === 'rendering') {
        setTimeout(() => pollAnimationStatus(animationId), 1000);
      } else {
        setIsPolling(false);
        setIsRendering(false);
      }
    } catch (error) {
      console.error('Failed to poll animation status:', error);
      setIsPolling(false);
      setIsRendering(false);
    }
  };

  const handleRender = () => {
    if (!selectedScene) return;

    renderMutation.mutate({
      scene_id: selectedScene.id,
      parameters,
      quality,
      preview: false,
    });
  };

  const handlePreview = () => {
    if (!selectedScene) return;

    renderMutation.mutate({
      scene_id: selectedScene.id,
      parameters,
      quality: 'low_quality',
      preview: true,
    });
  };

  const videoUrl = currentAnimation?.video_url
    ? `http://localhost:8000${currentAnimation.video_url}`
    : null;
  
  // Extract filename from video_url for the new endpoint
  const videoFilename = currentAnimation?.video_url?.split('/').pop();

  return (
    <div className="space-y-4">
      {/* Video Player */}
      <div className="aspect-video bg-gray-900 rounded-lg overflow-hidden shadow-inner relative">
        {videoUrl && currentAnimation?.status === 'completed' ? (
          <VideoPlayer 
            src={videoUrl}
            onError={(e) => {
              console.error('Video playback error:', e);
              console.log('Attempted video URL:', videoUrl);
            }}
            onLoad={() => {
              console.log('Video loaded successfully:', videoUrl);
            }}
          />
        ) : (
          <div className="flex items-center justify-center h-full">
            {isRendering ? (
              <div className="text-center">
                <div className="relative">
                  <div className="w-16 h-16 border-4 border-purple-500/30 rounded-full"></div>
                  <div className="absolute top-0 left-0 w-16 h-16 border-4 border-purple-500 rounded-full animate-spin border-t-transparent"></div>
                </div>
                <p className="text-white mt-4">
                  {currentAnimation?.status === 'rendering' ? 'Rendering animation...' : 'Preparing...'}
                </p>
              </div>
            ) : currentAnimation?.status === 'failed' ? (
              <div className="text-center max-w-md mx-auto p-6">
                <div className="text-4xl mb-4">⚠️</div>
                <p className="text-red-400 text-lg mb-2">Rendering failed</p>
                <p className="text-gray-400 text-sm">{currentAnimation.error}</p>
                <button
                  onClick={handleRender}
                  className="mt-4 px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition-colors"
                >
                  Try Again
                </button>
              </div>
            ) : (
              <div className="text-center">
                <div className="text-6xl mb-4">🎬</div>
                <p className="text-gray-400">Click render to generate animation</p>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Control Buttons */}
      <div className="flex gap-4">
        <button
          onClick={handlePreview}
          disabled={isRendering || !selectedScene}
          className="flex-1 bg-gray-700 text-white px-6 py-3 rounded-lg hover:bg-gray-600 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 font-medium"
        >
          🎥 Preview (Fast)
        </button>
        <button
          onClick={handleRender}
          disabled={isRendering || !selectedScene}
          className="flex-1 bg-gradient-to-r from-blue-600 to-purple-600 text-white px-6 py-3 rounded-lg hover:from-blue-700 hover:to-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 font-medium shadow-lg"
        >
          {isRendering ? '⚙️ Rendering...' : '🚀 Render Animation'}
        </button>
      </div>

      {/* Quality Selector */}
      <div className="flex items-center justify-between bg-gray-700/50 rounded-lg p-4">
        <span className="text-gray-300 font-medium">Render Quality:</span>
        <select
          value={quality}
          onChange={(e) => useAnimationStore.getState().setQuality(e.target.value as any)}
          className="bg-gray-700 border border-gray-600 rounded-lg px-4 py-2 text-white focus:outline-none focus:border-purple-500 transition-colors"
          disabled={isRendering}
        >
          <option value="low_quality">Low (480p) - Fast</option>
          <option value="medium_quality">Medium (720p) - Balanced</option>
          <option value="high_quality">High (1080p) - Best Quality</option>
        </select>
      </div>
    </div>
  );
}