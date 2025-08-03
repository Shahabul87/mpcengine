'use client';

import { useState, useEffect } from 'react';

export default function Debug() {
  const [testResults, setTestResults] = useState<any>({});
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    runTests();
  }, []);

  const runTests = async () => {
    setLoading(true);
    const results: any = {};

    // Test 1: Backend API connectivity
    try {
      const response = await fetch('http://localhost:8000/health');
      const data = await response.json();
      results.backendHealth = { success: true, data };
    } catch (error) {
      results.backendHealth = { success: false, error: (error as Error).toString() };
    }

    // Test 2: Get available videos
    try {
      const response = await fetch('http://localhost:8000/test-video');
      const data = await response.json();
      results.availableVideos = { success: true, data };
    } catch (error) {
      results.availableVideos = { success: false, error: (error as Error).toString() };
    }

    // Test 3: Test video playback
    try {
      const videoTest = await fetch('http://localhost:8000/static/videos/a7eb3bbccce0ebc51660a6da6175bd85.mp4', {
        method: 'HEAD'
      });
      results.videoAccess = { 
        success: videoTest.ok, 
        status: videoTest.status,
        headers: Object.fromEntries(videoTest.headers.entries())
      };
    } catch (error) {
      results.videoAccess = { success: false, error: (error as Error).toString() };
    }

    // Test 4: API subjects endpoint
    try {
      const response = await fetch('http://localhost:8000/api/v1/animations/subjects');
      const data = await response.json();
      results.apiSubjects = { success: true, data };
    } catch (error) {
      results.apiSubjects = { success: false, error: (error as Error).toString() };
    }

    setTestResults(results);
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gray-900 p-8">
      <h1 className="text-3xl font-bold text-white mb-8">MPC Engine Debug Page</h1>
      
      {loading ? (
        <div className="text-white">Running tests...</div>
      ) : (
        <div className="space-y-6">
          {/* Backend Health Check */}
          <div className="bg-gray-800 p-6 rounded-lg">
            <h2 className="text-xl font-semibold text-white mb-4">Backend Health Check</h2>
            <pre className="text-sm text-gray-300 overflow-x-auto">
              {JSON.stringify(testResults.backendHealth, null, 2)}
            </pre>
          </div>

          {/* Available Videos */}
          <div className="bg-gray-800 p-6 rounded-lg">
            <h2 className="text-xl font-semibold text-white mb-4">Available Videos</h2>
            <pre className="text-sm text-gray-300 overflow-x-auto">
              {JSON.stringify(testResults.availableVideos, null, 2)}
            </pre>
          </div>

          {/* Video Access Test */}
          <div className="bg-gray-800 p-6 rounded-lg">
            <h2 className="text-xl font-semibold text-white mb-4">Direct Video Access Test</h2>
            <pre className="text-sm text-gray-300 overflow-x-auto">
              {JSON.stringify(testResults.videoAccess, null, 2)}
            </pre>
          </div>

          {/* API Subjects Test */}
          <div className="bg-gray-800 p-6 rounded-lg">
            <h2 className="text-xl font-semibold text-white mb-4">API Subjects Endpoint</h2>
            <pre className="text-sm text-gray-300 overflow-x-auto">
              {JSON.stringify(testResults.apiSubjects, null, 2)}
            </pre>
          </div>

          {/* Video Player Tests */}
          {testResults.availableVideos?.success && testResults.availableVideos.data.videos.length > 0 && (
            <div className="bg-gray-800 p-6 rounded-lg">
              <h2 className="text-xl font-semibold text-white mb-4">Video Player Test</h2>
              <div className="space-y-4">
                {testResults.availableVideos.data.videos.slice(0, 2).map((video: any, index: number) => (
                  <div key={index}>
                    <h3 className="text-white mb-2">Video {index + 1}: {video.filename}</h3>
                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <h4 className="text-sm text-gray-400 mb-1">Static URL (CORS issue)</h4>
                        <div className="aspect-video bg-black rounded overflow-hidden">
                          <video
                            src={video.full_url}
                            controls
                            className="w-full h-full"
                            onLoadedData={() => console.log(`Static video ${index + 1} loaded`)}
                            onError={(e) => console.error(`Static video ${index + 1} error:`, e)}
                          />
                        </div>
                      </div>
                      <div>
                        <h4 className="text-sm text-gray-400 mb-1">Custom Endpoint (Fixed)</h4>
                        <div className="aspect-video bg-black rounded overflow-hidden">
                          <video
                            src={`http://localhost:8000/videos/${video.filename}`}
                            controls
                            className="w-full h-full"
                            onLoadedData={() => console.log(`Custom video ${index + 1} loaded`)}
                            onError={(e) => console.error(`Custom video ${index + 1} error:`, e)}
                          />
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      <button
        onClick={runTests}
        className="mt-6 bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700"
      >
        Re-run Tests
      </button>
    </div>
  );
}