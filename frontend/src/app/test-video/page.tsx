'use client';

import { useState, useEffect } from 'react';

export default function TestVideo() {
  const [videos, setVideos] = useState<string[]>([]);
  const [error, setError] = useState<string>('');

  useEffect(() => {
    // Test direct access to a known video
    const testVideos = [
      'http://localhost:8000/static/videos/a7eb3bbccce0ebc51660a6da6175bd85.mp4',
      'http://localhost:8000/static/videos/26353ce06963e564c28868da8615c3cf.mp4',
    ];
    setVideos(testVideos);
  }, []);

  return (
    <div className="min-h-screen bg-gray-900 p-8">
      <h1 className="text-2xl font-bold text-white mb-8">Video Test Page</h1>
      
      <div className="space-y-8">
        {videos.map((videoUrl, index) => (
          <div key={index} className="bg-gray-800 p-6 rounded-lg">
            <h2 className="text-white mb-4">Video {index + 1}</h2>
            <div className="aspect-video bg-black rounded overflow-hidden">
              <video
                src={videoUrl}
                controls
                className="w-full h-full"
                onError={(e) => {
                  console.error(`Video ${index + 1} error:`, e);
                  setError(`Video ${index + 1} failed to load`);
                }}
                onLoadedData={() => {
                  console.log(`Video ${index + 1} loaded successfully`);
                }}
              >
                Your browser does not support the video tag.
              </video>
            </div>
            <p className="text-gray-400 mt-2 text-sm break-all">{videoUrl}</p>
          </div>
        ))}
        
        {error && (
          <div className="bg-red-900/20 border border-red-500 p-4 rounded-lg">
            <p className="text-red-400">{error}</p>
          </div>
        )}

        <div className="bg-gray-800 p-6 rounded-lg">
          <h2 className="text-white mb-4">Fetch Test</h2>
          <button
            onClick={async () => {
              try {
                const response = await fetch('http://localhost:8000/api/animations/subjects');
                const data = await response.json();
                console.log('API Response:', data);
                alert('API is accessible! Check console for response.');
              } catch (err) {
                console.error('API Error:', err);
                alert('API Error: ' + err);
              }
            }}
            className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          >
            Test API Connection
          </button>
        </div>
      </div>
    </div>
  );
}