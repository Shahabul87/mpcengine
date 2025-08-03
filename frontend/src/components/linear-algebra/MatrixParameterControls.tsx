'use client';

import { motion } from 'framer-motion';
import { useTranslations } from 'next-intl';

export interface MatrixParameterControlsProps {
  matrixA: number[][];
  matrixB: number[][];
  onMatrixAChange: (matrix: number[][]) => void;
  onMatrixBChange: (matrix: number[][]) => void;
  animationType: 'multiplication' | 'transformation' | 'eigenvalues';
  onAnimationTypeChange: (type: 'multiplication' | 'transformation' | 'eigenvalues') => void;
  isPlaying: boolean;
  onPlayingChange: (playing: boolean) => void;
  speed: number;
  onSpeedChange: (speed: number) => void;
  showGrid: boolean;
  onShowGridChange: (show: boolean) => void;
  showVectors: boolean;
  onShowVectorsChange: (show: boolean) => void;
}

export default function MatrixParameterControls({
  matrixA,
  matrixB,
  onMatrixAChange,
  onMatrixBChange,
  animationType,
  onAnimationTypeChange,
  isPlaying,
  onPlayingChange,
  speed,
  onSpeedChange,
  showGrid,
  onShowGridChange,
  showVectors,
  onShowVectorsChange,
}: MatrixParameterControlsProps) {
  const t = useTranslations('linearAlgebra');

  const updateMatrixA = (row: number, col: number, value: number) => {
    const newMatrix = matrixA.map((r, i) =>
      r.map((c, j) => (i === row && j === col ? value : c))
    );
    onMatrixAChange(newMatrix);
  };

  const updateMatrixB = (row: number, col: number, value: number) => {
    const newMatrix = matrixB.map((r, i) =>
      r.map((c, j) => (i === row && j === col ? value : c))
    );
    onMatrixBChange(newMatrix);
  };

  const presetMatrices = [
    { name: 'Identity', matrix: [[1, 0], [0, 1]] },
    { name: 'Rotation', matrix: [[0, -1], [1, 0]] },
    { name: 'Scale 2x', matrix: [[2, 0], [0, 2]] },
    { name: 'Shear', matrix: [[1, 1], [0, 1]] }
  ];

  return (
    <div className="bg-white/10 backdrop-blur-sm rounded-2xl p-6 space-y-6">
      {/* Animation Type Selection */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6 }}
      >
        <h3 className="text-white font-semibold mb-4">Animation Type</h3>
        <div className="grid grid-cols-1 gap-2">
          {[
            { key: 'transformation', label: 'Linear Transformation' },
            { key: 'multiplication', label: 'Matrix Multiplication' },
            { key: 'eigenvalues', label: 'Eigenvalues' }
          ].map((type) => (
            <button
              key={type.key}
              onClick={() => onAnimationTypeChange(type.key as any)}
              className={`w-full px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                animationType === type.key
                  ? 'bg-blue-600 text-white'
                  : 'bg-white/10 text-gray-300 hover:bg-white/20'
              }`}
            >
              {type.label}
            </button>
          ))}
        </div>
      </motion.div>

      {/* Matrix A Input */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6, delay: 0.1 }}
      >
        <h3 className="text-white font-semibold mb-4">Matrix A</h3>
        <div className="grid grid-cols-2 gap-3 bg-black/30 p-4 rounded-lg">
          {matrixA.map((row, i) =>
            row.map((value, j) => (
              <input
                key={`a-${i}-${j}`}
                type="number"
                step="0.1"
                value={value}
                onChange={(e) => updateMatrixA(i, j, parseFloat(e.target.value) || 0)}
                className="w-full px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-center font-mono"
              />
            ))
          )}
        </div>
      </motion.div>

      {/* Matrix B Input (for multiplication) */}
      {animationType === 'multiplication' && (
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
        >
          <h3 className="text-white font-semibold mb-4">Matrix B</h3>
          <div className="grid grid-cols-2 gap-3 bg-black/30 p-4 rounded-lg">
            {matrixB.map((row, i) =>
              row.map((value, j) => (
                <input
                  key={`b-${i}-${j}`}
                  type="number"
                  step="0.1"
                  value={value}
                  onChange={(e) => updateMatrixB(i, j, parseFloat(e.target.value) || 0)}
                  className="w-full px-3 py-2 bg-gray-700 text-white rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-center font-mono"
                />
              ))
            )}
          </div>
        </motion.div>
      )}

      {/* Preset Matrices */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6, delay: 0.3 }}
      >
        <h3 className="text-white font-semibold mb-4">Preset Matrices</h3>
        <div className="grid grid-cols-2 gap-2">
          {presetMatrices.map((preset) => (
            <button
              key={preset.name}
              onClick={() => onMatrixAChange(preset.matrix)}
              className="px-3 py-2 bg-blue-600 text-white rounded text-sm hover:bg-blue-700 transition-colors"
            >
              {preset.name}
            </button>
          ))}
        </div>
      </motion.div>

      {/* Animation Controls */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6, delay: 0.4 }}
      >
        <h3 className="text-white font-semibold mb-4">Controls</h3>
        
        {/* Play/Pause */}
        <div className="space-y-4">
          <button
            onClick={() => onPlayingChange(!isPlaying)}
            className={`w-full px-4 py-2 rounded-lg font-medium transition-colors ${
              isPlaying
                ? 'bg-red-600 hover:bg-red-700 text-white'
                : 'bg-green-600 hover:bg-green-700 text-white'
            }`}
          >
            {isPlaying ? '⏸ Pause' : '▶ Play'}
          </button>

          {/* Speed Control */}
          <div className="space-y-2">
            <div className="flex justify-between items-center">
              <label className="text-white font-medium">Speed</label>
              <span className="text-blue-400 font-mono text-sm">{speed.toFixed(1)}x</span>
            </div>
            <input
              type="range"
              min="0.1"
              max="3"
              step="0.1"
              value={speed}
              onChange={(e) => onSpeedChange(parseFloat(e.target.value))}
              className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer"
            />
          </div>

          {/* Display Options */}
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <label className="text-white font-medium">Show Grid</label>
              <button
                onClick={() => onShowGridChange(!showGrid)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  showGrid ? 'bg-blue-600' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    showGrid ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>

            <div className="flex items-center justify-between">
              <label className="text-white font-medium">Show Vectors</label>
              <button
                onClick={() => onShowVectorsChange(!showVectors)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                  showVectors ? 'bg-blue-600' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    showVectors ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
          </div>
        </div>
      </motion.div>
    </div>
  );
}