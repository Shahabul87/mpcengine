'use client';

import { Scene } from '@/types';
import Link from 'next/link';

interface SceneCardProps {
  scene: Scene;
}

export default function SceneCard({ scene }: SceneCardProps) {
  return (
    <Link href={`/animations/${scene.id}`}>
      <div className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow p-6 cursor-pointer">
        <h3 className="text-lg font-semibold text-gray-900 mb-2">{scene.name}</h3>
        <p className="text-gray-600 text-sm mb-4">{scene.description}</p>
        <div className="flex items-center justify-between">
          <span className="text-sm text-purple-600 font-medium capitalize">{scene.subject}</span>
          <span className="text-xs text-gray-500">{scene.parameters?.length || 0} parameters</span>
        </div>
      </div>
    </Link>
  );
}