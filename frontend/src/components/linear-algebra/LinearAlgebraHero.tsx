'use client';

import { motion } from 'framer-motion';
import { useTranslations } from 'next-intl';
import { useMemo } from 'react';

// Deterministic particle generator for hydration safety
function createDeterministicParticles(count: number, bounds: { width: number; height: number }, seed: number) {
  let randomSeed = seed;
  
  const seededRandom = () => {
    randomSeed = (randomSeed * 9301 + 49297) % 233280;
    return randomSeed / 233280;
  };

  return Array.from({ length: count }, (_, i) => ({
    id: i,
    x: seededRandom() * bounds.width,
    y: seededRandom() * bounds.height,
    size: 2 + seededRandom() * 4,
    opacity: 0.3 + seededRandom() * 0.7,
    duration: 3 + seededRandom() * 4,
  }));
}

export default function LinearAlgebraHero() {
  const t = useTranslations('linearAlgebra');
  
  // Create deterministic floating particles
  const floatingParticles = useMemo(() => {
    return createDeterministicParticles(15, { width: 800, height: 600 }, 67890);
  }, []);

  // Mathematical symbols for animation
  const mathSymbols = ['λ', '∇', '∑', '∏', '∫', '∂', '∞', '√', '≈', '≡', '⊕', '⊗'];

  return (
    <div className="relative bg-gradient-to-br from-purple-900 via-blue-900 to-indigo-900 text-white min-h-[80vh] flex items-center justify-center overflow-hidden">
      {/* Animated background particles */}
      {floatingParticles.map((particle) => (
        <motion.div
          key={particle.id}
          className="absolute rounded-full bg-white"
          style={{
            width: particle.size,
            height: particle.size,
            opacity: particle.opacity * 0.4,
          }}
          animate={{
            x: [particle.x, particle.x + 50, particle.x - 50, particle.x],
            y: [particle.y, particle.y - 30, particle.y + 30, particle.y],
          }}
          transition={{
            duration: particle.duration,
            repeat: Infinity,
            ease: "easeInOut",
          }}
        />
      ))}

      {/* Floating mathematical symbols */}
      {mathSymbols.map((symbol, index) => (
        <motion.div
          key={symbol + index}
          className="absolute text-white/20 text-4xl font-bold"
          style={{
            left: `${10 + (index * 8) % 80}%`,
            top: `${20 + (index * 12) % 60}%`,
          }}
          animate={{
            y: [0, -20, 0],
            rotate: [0, 5, -5, 0],
            opacity: [0.1, 0.3, 0.1],
          }}
          transition={{
            duration: 4 + (index % 3),
            repeat: Infinity,
            delay: index * 0.5,
          }}
        >
          {symbol}
        </motion.div>
      ))}

      {/* Matrix visualization */}
      <motion.div
        className="absolute right-10 top-1/2 transform -translate-y-1/2 hidden lg:block"
        initial={{ opacity: 0, scale: 0.8 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 1, delay: 0.5 }}
      >
        <div className="text-blue-200 font-mono text-sm">
          <div className="border-l-2 border-r-2 border-blue-300 px-4 py-2">
            <div className="grid grid-cols-3 gap-4">
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity }}>1</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 0.2 }}>0</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 0.4 }}>2</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 0.6 }}>0</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 0.8 }}>1</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 1.0 }}>0</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 1.2 }}>0</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 1.4 }}>0</motion.span>
              <motion.span animate={{ opacity: [0.5, 1, 0.5] }} transition={{ duration: 2, repeat: Infinity, delay: 1.6 }}>1</motion.span>
            </div>
          </div>
        </div>
      </motion.div>

      {/* Main content */}
      <div className="text-center z-10 max-w-4xl mx-auto px-6">
        <motion.h1
          className="text-5xl md:text-7xl font-bold mb-6 bg-clip-text text-transparent bg-gradient-to-r from-white to-blue-200"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          {t('title')}
        </motion.h1>
        
        <motion.h2
          className="text-xl md:text-2xl mb-8 text-blue-200"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.2 }}
        >
          {t('subtitle')}
        </motion.h2>
        
        <motion.p
          className="text-lg md:text-xl mb-10 leading-relaxed text-gray-300 max-w-3xl mx-auto"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.4 }}
        >
          {t('description')}
        </motion.p>

        <motion.div
          className="flex flex-col sm:flex-row gap-4 justify-center"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.6 }}
        >
          <motion.button
            className="bg-white text-purple-900 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition-colors"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            {t('exploreMatrices')}
          </motion.button>
          <motion.button
            className="border-2 border-white text-white px-8 py-3 rounded-lg font-semibold hover:bg-white hover:text-purple-900 transition-colors"
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            {t('learnTransformations')}
          </motion.button>
        </motion.div>
      </div>

      {/* Bottom gradient overlay */}
      <div className="absolute bottom-0 left-0 right-0 h-32 bg-gradient-to-t from-gray-50 to-transparent" />
    </div>
  );
}