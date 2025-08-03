'use client';

import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { scenesApi, Scene } from '@/lib/api';
import PhysicsSceneSelector from './PhysicsSceneSelector';
import AnimationViewer from '../AnimationViewer';
import ParameterControls from '../ParameterControls';
import { motion } from 'framer-motion';

interface PhysicsAnimationStudioProps {
  onBack: () => void;
}

export default function PhysicsAnimationStudio({ onBack }: PhysicsAnimationStudioProps) {
  const [selectedCategory, setSelectedCategory] = useState<string>('all');
  
  // Fetch physics scenes
  const { data: scenes = [], isLoading } = useQuery({
    queryKey: ['scenes', 'physics'],
    queryFn: () => scenesApi.list('physics'),
  });

  // Define physics categories
  const categories = [
    { id: 'all', name: 'All Topics', icon: '🔬' },
    { id: 'mechanics', name: 'Mechanics', icon: '⚙️' },
    { id: 'waves', name: 'Waves', icon: '🌊' },
    { id: 'electromagnetics', name: 'E&M', icon: '⚡' },
    { id: 'thermodynamics', name: 'Thermo', icon: '🔥' },
    { id: 'optics', name: 'Optics', icon: '🔍' },
    { id: 'modern', name: 'Modern', icon: '⚛️' },
  ];

  // Filter scenes by category
  const filteredScenes = scenes.filter(scene => {
    if (selectedCategory === 'all') return true;
    
    const categoryMap: { [key: string]: string[] } = {
      mechanics: ['projectile', 'pendulum', 'collision', 'spring'],
      waves: ['wave', 'interference', 'sound', 'oscillation'],
      electromagnetics: ['electric', 'magnetic', 'electromagnetic', 'charge'],
      thermodynamics: ['gas', 'heat', 'thermal', 'engine'],
      optics: ['ray', 'lens', 'mirror', 'diffraction'],
      modern: ['quantum', 'atomic', 'relativity', 'nuclear'],
    };

    const keywords = categoryMap[selectedCategory] || [];
    return keywords.some(keyword => 
      scene.id.toLowerCase().includes(keyword) || 
      scene.name.toLowerCase().includes(keyword)
    );
  });

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-4 border-blue-500 border-t-transparent mx-auto mb-4"></div>
          <p className="text-white">Loading physics simulations...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 to-black">
      {/* Header */}
      <header className="bg-black/50 backdrop-blur-md border-b border-gray-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <button
                onClick={onBack}
                className="text-gray-400 hover:text-white transition-colors"
              >
                ← Back
              </button>
              <h1 className="text-2xl font-bold text-white">Physics Animation Studio</h1>
            </div>
            <div className="flex items-center space-x-2">
              {categories.map((cat) => (
                <button
                  key={cat.id}
                  onClick={() => setSelectedCategory(cat.id)}
                  className={`px-4 py-2 rounded-lg font-medium transition-all duration-200 ${
                    selectedCategory === cat.id
                      ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white'
                      : 'bg-gray-800 text-gray-300 hover:bg-gray-700'
                  }`}
                >
                  <span className="mr-2">{cat.icon}</span>
                  {cat.name}
                </button>
              ))}
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Scene Selection */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5 }}
            className="lg:col-span-1"
          >
            <div className="bg-gray-800 rounded-xl p-6 shadow-2xl">
              <h2 className="text-xl font-bold text-white mb-4 flex items-center">
                <span className="mr-2">🎬</span>
                Select Simulation
              </h2>
              <PhysicsSceneSelector scenes={filteredScenes} />
            </div>
          </motion.div>

          {/* Animation Viewer and Controls */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5 }}
            className="lg:col-span-2 space-y-8"
          >
            {/* Animation Viewer */}
            <div className="bg-gray-800 rounded-xl p-6 shadow-2xl">
              <h2 className="text-xl font-bold text-white mb-4 flex items-center">
                <span className="mr-2">🎥</span>
                Animation Preview
              </h2>
              <AnimationViewer />
            </div>

            {/* Parameter Controls */}
            <div className="bg-gray-800 rounded-xl p-6 shadow-2xl">
              <h2 className="text-xl font-bold text-white mb-4 flex items-center">
                <span className="mr-2">🎛️</span>
                Simulation Parameters
              </h2>
              <ParameterControls />
            </div>
          </motion.div>
        </div>

        {/* Physics Info Panel */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.2 }}
          className="mt-8 bg-gray-800 rounded-xl p-6 shadow-2xl"
        >
          <h2 className="text-xl font-bold text-white mb-4 flex items-center">
            <span className="mr-2">📚</span>
            Physics Concepts
          </h2>
          <PhysicsConceptInfo />
        </motion.div>
      </div>
    </div>
  );
}

// Physics concept information component
function PhysicsConceptInfo() {
  const { selectedScene } = useAnimationStore();
  
  if (!selectedScene) {
    return (
      <div className="text-center text-gray-400 py-8">
        Select a simulation to see related physics concepts and equations
      </div>
    );
  }

  // Get concept info based on scene
  const conceptInfo = getPhysicsConceptInfo(selectedScene.id);

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div>
        <h3 className="text-lg font-semibold text-white mb-2">Key Concepts</h3>
        <ul className="space-y-2 text-gray-300">
          {conceptInfo.concepts.map((concept, index) => (
            <li key={index} className="flex items-start">
              <span className="text-blue-400 mr-2">•</span>
              {concept}
            </li>
          ))}
        </ul>
      </div>
      <div>
        <h3 className="text-lg font-semibold text-white mb-2">Equations</h3>
        <div className="space-y-2">
          {conceptInfo.equations.map((eq, index) => (
            <div key={index} className="bg-gray-900 rounded p-3 font-mono text-sm text-green-400">
              {eq}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

// Helper function to get physics concept info
function getPhysicsConceptInfo(sceneId: string) {
  const conceptMap: { [key: string]: { concepts: string[], equations: string[] } } = {
    projectile_motion: {
      concepts: [
        "Independence of horizontal and vertical motion",
        "Constant acceleration due to gravity",
        "Parabolic trajectory",
        "Maximum range at 45° angle"
      ],
      equations: [
        "x(t) = v₀ₓ·t",
        "y(t) = v₀ᵧ·t - ½g·t²",
        "Range = v₀²·sin(2θ)/g",
        "Max height = v₀²·sin²(θ)/(2g)"
      ]
    },
    simple_pendulum: {
      concepts: [
        "Simple harmonic motion",
        "Restoring force proportional to displacement",
        "Energy conservation",
        "Period independent of mass"
      ],
      equations: [
        "T = 2π√(L/g)",
        "ω = √(g/L)",
        "θ(t) = θ₀·cos(ωt + φ)",
        "E = ½mL²ω²θ₀²"
      ]
    },
    wave_interference: {
      concepts: [
        "Superposition principle",
        "Constructive and destructive interference",
        "Path difference and phase difference",
        "Young's double slit experiment"
      ],
      equations: [
        "Path difference = d·sin(θ)",
        "Constructive: Δ = nλ",
        "Destructive: Δ = (n+½)λ",
        "Fringe spacing = λL/d"
      ]
    },
    electric_field: {
      concepts: [
        "Electric field as force per unit charge",
        "Field lines and equipotentials",
        "Superposition of fields",
        "Gauss's law"
      ],
      equations: [
        "E = kq/r²",
        "F = qE",
        "V = kq/r",
        "∮E·dA = Q/ε₀"
      ]
    },
    ideal_gas: {
      concepts: [
        "Kinetic theory of gases",
        "Maxwell-Boltzmann distribution",
        "Ideal gas assumptions",
        "Temperature as average kinetic energy"
      ],
      equations: [
        "PV = nRT",
        "KE_avg = (3/2)kT",
        "v_rms = √(3RT/M)",
        "P = (1/3)ρv²_rms"
      ]
    },
    ray_optics: {
      concepts: [
        "Law of reflection",
        "Snell's law of refraction",
        "Thin lens equation",
        "Total internal reflection"
      ],
      equations: [
        "θᵢ = θᵣ",
        "n₁sin(θ₁) = n₂sin(θ₂)",
        "1/f = 1/dₒ + 1/dᵢ",
        "M = -dᵢ/dₒ"
      ]
    }
  };

  return conceptMap[sceneId] || {
    concepts: ["Select a simulation to see concepts"],
    equations: ["Equations will appear here"]
  };
}

// Import the animation store
import { useAnimationStore } from '@/store/animationStore';