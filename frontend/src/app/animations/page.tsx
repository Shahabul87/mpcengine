'use client';

import React from 'react';
import { ProtectedRoute } from '@/components/auth/ProtectedRoute';
import AnimationStudio from '@/components/AnimationStudio';

export default function AnimationsPage() {
  return (
    <ProtectedRoute>
      <div className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold mb-8">Animation Studio</h1>
        <AnimationStudio onBack={() => {}} />
      </div>
    </ProtectedRoute>
  );
}