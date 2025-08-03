'use client';

import { useRef, useState, useEffect } from 'react';

interface VideoPlayerProps {
  src: string;
  onError?: (error: any) => void;
  onLoad?: () => void;
}

export default function VideoPlayer({ src, onError, onLoad }: VideoPlayerProps) {
  const videoRef = useRef<HTMLVideoElement>(null);
  const [error, setError] = useState<string>('');
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    if (!src || src.trim() === '') {
      setError('No video source provided');
      setIsLoading(false);
      return;
    }
    
    setError('');
    setIsLoading(true);
  }, [src]);

  const handleError = (e: any) => {
    let isTestVideo = src.includes('test-video.mp4');
    
    // Only log errors for non-test videos (real video issues)
    if (!isTestVideo) {
      console.error('Video error for src:', src, 'Error details:', e);
      console.error('Video element error code:', videoRef.current?.error?.code);
      console.error('Video element error message:', videoRef.current?.error?.message);
    }
    
    let errorMsg = 'Video not available';
    
    // Provide more specific error messages based on error code
    if (videoRef.current?.error) {
      switch (videoRef.current.error.code) {
        case MediaError.MEDIA_ERR_ABORTED:
          errorMsg = 'Video loading was aborted';
          break;
        case MediaError.MEDIA_ERR_NETWORK:
          errorMsg = isTestVideo ? 'Mock video - rendering system not fully configured' : 'Network error while loading video';
          break;
        case MediaError.MEDIA_ERR_DECODE:
          errorMsg = 'Video format not supported';
          break;
        case MediaError.MEDIA_ERR_SRC_NOT_SUPPORTED:
          errorMsg = isTestVideo ? 'Demo mode - actual video rendering coming soon' : 'Video source not found';
          break;
        default:
          errorMsg = isTestVideo ? 'Video rendering system in demo mode' : 'Video loading failed';
      }
    }
    
    setError(errorMsg);
    setIsLoading(false);
    onError?.(e);
  };

  const handleLoadedData = () => {
    setIsLoading(false);
    setError('');
    onLoad?.();
  };

  const handleCanPlay = () => {
    setIsLoading(false);
  };

  if (error) {
    const isTestVideo = src.includes('test-video.mp4');
    
    return (
      <div className="flex items-center justify-center h-full bg-gray-900 rounded-lg">
        <div className="text-center p-6">
          <div className="text-4xl mb-4">{isTestVideo ? '🎬' : '❌'}</div>
          <p className={`mb-2 ${isTestVideo ? 'text-yellow-400' : 'text-red-400'}`}>
            {isTestVideo ? 'Demo Mode' : 'Video Loading Error'}
          </p>
          <p className="text-gray-400 text-sm mb-4">{error}</p>
          {isTestVideo ? (
            <div className="bg-yellow-900/30 border border-yellow-700 rounded-lg p-4">
              <p className="text-yellow-200 text-sm">
                🔧 The video rendering system is running in demo mode. 
                To see actual animations, ensure Manim is properly installed on the backend.
              </p>
            </div>
          ) : (
            <button
              onClick={() => {
                setError('');
                setIsLoading(true);
                if (videoRef.current) {
                  videoRef.current.load();
                }
              }}
              className="mt-4 px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
            >
              Retry
            </button>
          )}
        </div>
      </div>
    );
  }

  return (
    <div className="relative w-full h-full">
      {isLoading && (
        <div className="absolute inset-0 flex items-center justify-center bg-gray-900 rounded-lg">
          <div className="text-center">
            <div className="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mb-4"></div>
            <p className="text-gray-400">Loading video...</p>
          </div>
        </div>
      )}
      <video
        ref={videoRef}
        src={src}
        controls
        className="w-full h-full object-contain"
        onError={handleError}
        onLoadedData={handleLoadedData}
        onCanPlay={handleCanPlay}
        preload="metadata"
      >
        Your browser does not support the video tag.
      </video>
    </div>
  );
}