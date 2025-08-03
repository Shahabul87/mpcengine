'use client';

import { motion } from 'framer-motion';
import { useState, useEffect, useMemo } from 'react';
import ClientOnly from '@/components/ClientOnly';
import { createDeterministicParticles } from '@/utils/hydration-safe';

interface PhysicsHeroProps {
  onGetStarted: () => void;
}

export default function PhysicsHero({ onGetStarted }: PhysicsHeroProps) {
  // Generate stable particle data using hydration-safe utilities
  const particles = useMemo(() => {
    return createDeterministicParticles(
      20, 
      { width: 800, height: 600 }, 
      12345 // Consistent seed for PhysicsHero
    );
  }, []);

  return (
    <section className="relative overflow-hidden">
      {/* Animated Background */}
      <div className="absolute inset-0">
        {/* Orbital paths */}
        <svg className="absolute inset-0 w-full h-full opacity-20">
          <motion.circle
            cx="20%"
            cy="30%"
            r="100"
            fill="none"
            stroke="currentColor"
            strokeWidth="1"
            className="text-purple-400"
            initial={{ pathLength: 0 }}
            animate={{ pathLength: 1 }}
            transition={{ duration: 2, repeat: Infinity }}
          />
          <motion.circle
            cx="80%"
            cy="70%"
            r="150"
            fill="none"
            stroke="currentColor"
            strokeWidth="1"
            className="text-blue-400"
            initial={{ pathLength: 0 }}
            animate={{ pathLength: 1 }}
            transition={{ duration: 3, repeat: Infinity }}
          />
        </svg>
        
        {/* Floating particles */}
        {particles.map((particle) => (
          <motion.div
            key={particle.id}
            className="absolute w-2 h-2 bg-blue-400 rounded-full opacity-50"
            initial={{
              x: particle.initialX,
              y: particle.initialY,
            }}
            animate={{
              x: particle.animateX,
              y: particle.animateY,
            }}
            transition={{
              duration: particle.duration,
              repeat: Infinity,
              repeatType: "reverse",
            }}
          />
        ))}
      </div>

      <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 lg:py-32">
        <div className="text-center">
          <motion.h1
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="text-5xl lg:text-7xl font-bold text-white mb-6"
          >
            Interactive Physics
            <span className="block text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-600">
              Animations
            </span>
          </motion.h1>
          
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="text-xl lg:text-2xl text-gray-300 mb-8 max-w-3xl mx-auto"
          >
            Explore physics concepts from mechanics to quantum theory with interactive, 
            customizable animations designed for educational excellence.
          </motion.p>
          
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.4 }}
            className="flex flex-col sm:flex-row gap-4 justify-center"
          >
            <button
              onClick={onGetStarted}
              className="px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg font-semibold text-lg hover:from-blue-700 hover:to-purple-700 transform hover:scale-105 transition-all duration-200 shadow-xl"
            >
              🚀 Launch Physics Studio
            </button>
            <a
              href="#features"
              className="px-8 py-4 bg-gray-800 text-white rounded-lg font-semibold text-lg hover:bg-gray-700 transform hover:scale-105 transition-all duration-200 shadow-xl"
            >
              📚 Explore Topics
            </a>
          </motion.div>
          
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 1, delay: 0.6 }}
            className="mt-12 grid grid-cols-2 md:grid-cols-4 gap-8 max-w-4xl mx-auto"
          >
            {[
              { icon: "⚡", label: "Mechanics" },
              { icon: "🌊", label: "Waves" },
              { icon: "🔋", label: "Electromagnetics" },
              { icon: "🔬", label: "Optics" },
            ].map((item, index) => (
              <div
                key={index}
                className="text-center p-4 bg-white/10 backdrop-blur-sm rounded-lg"
              >
                <div className="text-4xl mb-2">{item.icon}</div>
                <div className="text-white font-medium">{item.label}</div>
              </div>
            ))}
          </motion.div>
        </div>
      </div>
    </section>
  );
}