'use client';

import { useEffect, useState } from 'react';

export default function TestPage() {
  const [scenes, setScenes] = useState<any[]>([]);
  const [error, setError] = useState<string>('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://localhost:8000/api/v1/scenes/')
      .then(res => res.json())
      .then(data => {
        setScenes(data);
        setLoading(false);
      })
      .catch(err => {
        setError(err.toString());
        setLoading(false);
      });
  }, []);

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">API Test Page</h1>
      
      {loading && <p>Loading...</p>}
      {error && <p className="text-red-500">Error: {error}</p>}
      
      <div className="mt-4">
        <h2 className="text-xl font-semibold mb-2">Available Scenes:</h2>
        <pre className="bg-gray-100 p-4 rounded overflow-auto">
          {JSON.stringify(scenes, null, 2)}
        </pre>
      </div>
      
      <div className="mt-4">
        <h3 className="text-lg font-semibold mb-2">Scene List:</h3>
        <ul className="list-disc pl-5">
          {scenes.map((scene: any) => (
            <li key={scene.id}>
              {scene.name} ({scene.id}) - {scene.subject}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}