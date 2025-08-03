'use client';

import { useState, useEffect, useMemo } from 'react';
import { motion } from 'framer-motion';

export interface MatrixAnimationViewerProps {
  matrixA: number[][];
  matrixB: number[][];
  animationType: 'multiplication' | 'transformation' | 'eigenvalues';
  isPlaying: boolean;
  speed: number;
  showGrid: boolean;
  showVectors: boolean;
}

// Deterministic particle generator for hydration safety
function createDeterministicPoints(count: number, bounds: { width: number; height: number }, seed: number) {
  let randomSeed = seed;
  
  const seededRandom = () => {
    randomSeed = (randomSeed * 9301 + 49297) % 233280;
    return randomSeed / 233280;
  };

  return Array.from({ length: count }, (_, i) => ({
    id: i,
    x: (seededRandom() - 0.5) * bounds.width,
    y: (seededRandom() - 0.5) * bounds.height,
  }));
}

export default function MatrixAnimationViewer({
  matrixA,
  matrixB,
  animationType,
  isPlaying,
  speed,
  showGrid,
  showVectors
}: MatrixAnimationViewerProps) {
  const [animationStep, setAnimationStep] = useState(0);
  
  // Create deterministic points for consistent visualization
  const originalPoints = useMemo(() => {
    return createDeterministicPoints(20, { width: 200, height: 200 }, 54321);
  }, []);

  useEffect(() => {
    if (!isPlaying) return;
    
    const interval = setInterval(() => {
      setAnimationStep((prev) => (prev + 1) % 60);
    }, (1000 / speed) / 10);
    
    return () => clearInterval(interval);
  }, [isPlaying, speed]);

  // Transform points based on matrix
  const transformedPoints = useMemo(() => {
    const t = animationStep / 60; // Normalize to 0-1
    
    return originalPoints.map(point => {
      let newX = point.x;
      let newY = point.y;
      
      if (animationType === 'transformation') {
        // Apply linear transformation
        const factor = Math.sin(t * Math.PI * 2) * 0.5 + 0.5;
        const interpA = matrixA.map(row => row.map(val => val * factor));
        
        newX = interpA[0][0] * point.x + interpA[0][1] * point.y;
        newY = interpA[1][0] * point.x + interpA[1][1] * point.y;
      }
      
      return { ...point, x: newX, y: newY };
    });
  }, [originalPoints, matrixA, animationType, animationStep]);

  const multiplyMatrices = (a: number[][], b: number[][]): number[][] => {
    const result: number[][] = [];
    for (let i = 0; i < a.length; i++) {
      result[i] = [];
      for (let j = 0; j < b[0].length; j++) {
        result[i][j] = 0;
        for (let k = 0; k < b.length; k++) {
          result[i][j] += a[i][k] * b[k][j];
        }
      }
    }
    return result;
  };

  const renderMatrixDisplay = () => {
    if (animationType === 'multiplication') {
      const result = multiplyMatrices(matrixA, matrixB);
      
      return (
        <div className="flex items-center justify-center space-x-6 py-8">
          {/* Matrix A */}
          <div className="text-center">
            <div className="text-sm text-gray-400 mb-2">Matrix A</div>
            <div className="grid grid-cols-2 gap-2 border-l-2 border-r-2 border-blue-400 px-4 py-2">
              {matrixA.flat().map((val, i) => (
                <div key={i} className="bg-blue-500/20 p-3 text-white font-mono text-center rounded">
                  {val.toFixed(1)}
                </div>
              ))}
            </div>
          </div>

          {/* Multiplication symbol */}
          <div className="text-white text-2xl">×</div>

          {/* Matrix B */}
          <div className="text-center">
            <div className="text-sm text-gray-400 mb-2">Matrix B</div>
            <div className="grid grid-cols-2 gap-2 border-l-2 border-r-2 border-green-400 px-4 py-2">
              {matrixB.flat().map((val, i) => (
                <div key={i} className="bg-green-500/20 p-3 text-white font-mono text-center rounded">
                  {val.toFixed(1)}
                </div>
              ))}
            </div>
          </div>

          {/* Equals symbol */}
          <div className="text-white text-2xl">=</div>

          {/* Result */}
          <div className="text-center">
            <div className="text-sm text-gray-400 mb-2">Result</div>
            <div className="grid grid-cols-2 gap-2 border-l-2 border-r-2 border-purple-400 px-4 py-2">
              {result.flat().map((val, i) => (
                <motion.div
                  key={i}
                  className="bg-purple-500/20 p-3 text-white font-mono text-center rounded"
                  animate={{ scale: isPlaying ? [1, 1.1, 1] : 1 }}
                  transition={{ duration: 1, repeat: isPlaying ? Infinity : 0 }}
                >
                  {val.toFixed(1)}
                </motion.div>
              ))}
            </div>
          </div>
        </div>
      );
    }

    return (
      <div className="text-center py-8">
        <div className="text-sm text-gray-400 mb-2">Transformation Matrix</div>
        <div className="grid grid-cols-2 gap-2 border-l-2 border-r-2 border-blue-400 px-4 py-2 inline-block">
          {matrixA.flat().map((val, i) => (
            <div key={i} className="bg-blue-500/20 p-3 text-white font-mono text-center rounded">
              {val.toFixed(1)}
            </div>
          ))}
        </div>
      </div>
    );
  };

  const renderVisualization = () => {
    if (animationType === 'transformation') {
      return (
        <div className="relative w-full h-80 bg-black/30 rounded-lg overflow-hidden">
          <svg width="100%" height="100%" viewBox="-250 -150 500 300" className="w-full h-full">
            {/* Grid */}
            {showGrid && (
              <g stroke="rgba(255,255,255,0.1)" strokeWidth="1">
                {Array.from({ length: 21 }, (_, i) => i - 10).map(i => (
                  <g key={i}>
                    <line x1={i * 25} y1={-150} x2={i * 25} y2={150} />
                    <line x1={-250} y1={i * 15} x2={250} y2={i * 15} />
                  </g>
                ))}
              </g>
            )}

            {/* Axes */}
            <g stroke="rgba(255,255,255,0.3)" strokeWidth="2">
              <line x1={-250} y1={0} x2={250} y2={0} />
              <line x1={0} y1={-150} x2={0} y2={150} />
            </g>

            {/* Original points (faded) */}
            {originalPoints.map(point => (
              <circle
                key={`orig-${point.id}`}
                cx={point.x}
                cy={-point.y}
                r="3"
                fill="rgba(100,149,237,0.3)"
              />
            ))}

            {/* Transformed points */}
            {transformedPoints.map(point => (
              <motion.circle
                key={`trans-${point.id}`}
                cx={point.x}
                cy={-point.y}
                r="4"
                fill="#ff6b6b"
                animate={{ r: [3, 5, 3] }}
                transition={{ duration: 2, repeat: Infinity, delay: point.id * 0.1 }}
              />
            ))}

            {/* Unit vectors */}
            {showVectors && (
              <g stroke="#00ff88" strokeWidth="3" fill="#00ff88">
                <g>
                  <line x1={0} y1={0} x2={matrixA[0][0] * 50} y2={-matrixA[1][0] * 50} />
                  <circle cx={matrixA[0][0] * 50} cy={-matrixA[1][0] * 50} r="4" />
                </g>
                <g>
                  <line x1={0} y1={0} x2={matrixA[0][1] * 50} y2={-matrixA[1][1] * 50} />
                  <circle cx={matrixA[0][1] * 50} cy={-matrixA[1][1] * 50} r="4" />
                </g>
              </g>
            )}
          </svg>
        </div>
      );
    }

    return (
      <div className="w-full h-80 bg-black/30 rounded-lg flex items-center justify-center">
        <div className="text-white text-center">
          <div className="text-4xl mb-4">🔢</div>
          <div className="text-lg">Matrix {animationType} visualization</div>
          <div className="text-sm text-gray-400 mt-2">
            {isPlaying ? 'Animation running...' : 'Click play to start animation'}
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="bg-white/10 backdrop-blur-sm rounded-2xl p-6 space-y-6">
      <div className="text-center">
        <h3 className="text-white text-xl font-semibold mb-2">
          {animationType === 'multiplication' && 'Matrix Multiplication'}
          {animationType === 'transformation' && 'Linear Transformation'}
          {animationType === 'eigenvalues' && 'Eigenvalue Analysis'}
        </h3>
        <p className="text-gray-300 text-sm">
          {animationType === 'multiplication' && 'Watch how matrices combine through multiplication'}
          {animationType === 'transformation' && 'See how matrices transform space and vectors'}
          {animationType === 'eigenvalues' && 'Explore eigenvalues and eigenvectors'}
        </p>
      </div>

      {renderMatrixDisplay()}
      {renderVisualization()}

      {/* Animation Info */}
      <div className="text-center text-sm text-gray-400">
        {isPlaying ? (
          <div className="flex items-center justify-center space-x-2">
            <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
            <span>Animation playing at {speed.toFixed(1)}x speed</span>
          </div>
        ) : (
          <span>Animation paused</span>
        )}
      </div>
    </div>
  );
}