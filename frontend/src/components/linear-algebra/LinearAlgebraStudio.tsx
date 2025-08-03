'use client';

import { motion } from 'framer-motion';
import { useTranslations } from 'next-intl';
import { useState } from 'react';
import MatrixAnimationViewer from './MatrixAnimationViewer';
import MatrixParameterControls from './MatrixParameterControls';

export default function LinearAlgebraStudio() {
  const t = useTranslations('linearAlgebra');
  
  const [matrixA, setMatrixA] = useState([[2, 1], [0, 1]]);
  const [matrixB, setMatrixB] = useState([[1, 0], [1, 2]]);
  const [animationType, setAnimationType] = useState<'multiplication' | 'transformation' | 'eigenvalues'>('transformation');
  const [isPlaying, setIsPlaying] = useState(false);
  const [speed, setSpeed] = useState(1);
  const [showGrid, setShowGrid] = useState(true);
  const [showVectors, setShowVectors] = useState(true);

  return (
    <section className="py-20 bg-gradient-to-br from-gray-900 to-purple-900">
      <div className="max-w-7xl mx-auto px-6">
        <motion.div
          className="text-center mb-16"
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">
            {t('studio')}
          </h2>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            {t('studioDescription')}
          </p>
        </motion.div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Parameter Controls */}
          <motion.div
            className="lg:col-span-1"
            initial={{ opacity: 0, x: -20 }}
            whileInView={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6 }}
          >
            <MatrixParameterControls
              matrixA={matrixA}
              matrixB={matrixB}
              onMatrixAChange={setMatrixA}
              onMatrixBChange={setMatrixB}
              animationType={animationType}
              onAnimationTypeChange={setAnimationType}
              isPlaying={isPlaying}
              onPlayingChange={setIsPlaying}
              speed={speed}
              onSpeedChange={setSpeed}
              showGrid={showGrid}
              onShowGridChange={setShowGrid}
              showVectors={showVectors}
              onShowVectorsChange={setShowVectors}
            />
          </motion.div>

          {/* Animation Viewer */}
          <motion.div
            className="lg:col-span-2"
            initial={{ opacity: 0, x: 20 }}
            whileInView={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
          >
            <MatrixAnimationViewer
              matrixA={matrixA}
              matrixB={matrixB}
              animationType={animationType}
              isPlaying={isPlaying}
              speed={speed}
              showGrid={showGrid}
              showVectors={showVectors}
            />
          </motion.div>
        </div>

        {/* Quick Presets */}
        <motion.div
          className="mt-16"
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.4 }}
        >
          <h3 className="text-2xl font-bold text-white mb-8 text-center">
            {t('quickPresets')}
          </h3>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[
              { name: 'Identity', matrix: [[1, 0], [0, 1]], color: 'bg-blue-600' },
              { name: 'Rotation', matrix: [[0, -1], [1, 0]], color: 'bg-green-600' },
              { name: 'Scale', matrix: [[2, 0], [0, 2]], color: 'bg-purple-600' },
              { name: 'Shear', matrix: [[1, 1], [0, 1]], color: 'bg-red-600' }
            ].map((preset, index) => (
              <motion.button
                key={preset.name}
                className={`${preset.color} text-white p-4 rounded-lg font-semibold hover:brightness-110 transition-all`}
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                onClick={() => setMatrixA(preset.matrix)}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: index * 0.1 }}
              >
                <div className="text-lg mb-2">{preset.name}</div>
                <div className="text-xs font-mono">
                  [{preset.matrix[0].join(', ')}]<br />
                  [{preset.matrix[1].join(', ')}]
                </div>
              </motion.button>
            ))}
          </div>
        </motion.div>

        {/* Educational Notes */}
        <motion.div
          className="mt-16 bg-white/10 backdrop-blur-sm rounded-2xl p-8"
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.6 }}
        >
          <h3 className="text-2xl font-bold text-white mb-6">
            {t('educationalNotes')}
          </h3>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-gray-300">
            <div>
              <h4 className="text-lg font-semibold text-white mb-3">
                {t('matrixTransformations')}
              </h4>
              <p className="leading-relaxed">
                {t('transformationsNote')}
              </p>
            </div>
            
            <div>
              <h4 className="text-lg font-semibold text-white mb-3">
                {t('eigenvaluesTitle')}
              </h4>
              <p className="leading-relaxed">
                {t('eigenvaluesNote')}
              </p>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}