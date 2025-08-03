'use client';

import { useState, useEffect, useRef } from 'react';
import { Scene } from '@/types';

interface FourierEngineProps {
  scene: Scene | null;
  parameters: Record<string, any>;
  videoUrl: string | null;
  isRendering: boolean;
}

export function FourierEngine({ scene, parameters, videoUrl, isRendering }: FourierEngineProps) {
  const [previewMode, setPreviewMode] = useState<'video' | 'interactive' | 'analysis'>('video');
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const animationRef = useRef<number>();

  // Interactive preview for simple Fourier concepts
  useEffect(() => {
    if (previewMode === 'interactive' && scene && canvasRef.current) {
      const canvas = canvasRef.current;
      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      const drawInteractivePreview = () => {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        // Set up coordinate system
        const centerX = canvas.width / 2;
        const centerY = canvas.height / 2;
        const scale = Math.min(canvas.width, canvas.height) / 8;

        // Draw axes
        ctx.strokeStyle = '#4B5563';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(0, centerY);
        ctx.lineTo(canvas.width, centerY);
        ctx.moveTo(centerX, 0);
        ctx.lineTo(centerX, canvas.height);
        ctx.stroke();

        // Draw based on scene type
        if (scene.id.includes('fourier_series')) {
          drawFourierSeriesPreview(ctx, centerX, centerY, scale);
        } else if (scene.id.includes('fourier_transform')) {
          drawFourierTransformPreview(ctx, centerX, centerY, scale);
        } else if (scene.id.includes('epicycles')) {
          drawEpicyclesPreview(ctx, centerX, centerY, scale);
        }
      };

      const drawFourierSeriesPreview = (ctx: CanvasRenderingContext2D, cx: number, cy: number, scale: number) => {
        const numTerms = Math.min(parameters.num_terms || 5, 10);
        const frequency = parameters.frequency || 1;
        const amplitude = parameters.amplitude || 1;
        
        // Draw individual harmonics if requested
        if (parameters.show_components) {
          for (let n = 1; n <= numTerms; n += 2) {
            ctx.strokeStyle = `hsl(${(n * 60) % 360}, 70%, 60%)`;
            ctx.lineWidth = 1;
            ctx.beginPath();
            
            for (let x = 0; x < canvas.width; x += 2) {
              const t = (x - cx) / scale;
              const y = cy - (amplitude * (4 / (n * Math.PI)) * Math.sin(n * frequency * t)) * scale;
              
              if (x === 0) {
                ctx.moveTo(x, y);
              } else {
                ctx.lineTo(x, y);
              }
            }
            ctx.stroke();
          }
        }

        // Draw combined wave
        ctx.strokeStyle = '#F59E0B';
        ctx.lineWidth = 3;
        ctx.beginPath();
        
        for (let x = 0; x < canvas.width; x += 1) {
          const t = (x - cx) / scale;
          let y_combined = 0;
          
          for (let n = 1; n <= numTerms; n += 2) {
            y_combined += amplitude * (4 / (n * Math.PI)) * Math.sin(n * frequency * t);
          }
          
          const y = cy - y_combined * scale;
          
          if (x === 0) {
            ctx.moveTo(x, y);
          } else {
            ctx.lineTo(x, y);
          }
        }
        ctx.stroke();
      };

      const drawFourierTransformPreview = (ctx: CanvasRenderingContext2D, cx: number, cy: number, scale: number) => {
        const freq = parameters.frequency || 2;
        const signalType = parameters.signal_type || 'sine';
        
        // Time domain (left half)
        ctx.strokeStyle = '#10B981';
        ctx.lineWidth = 2;
        ctx.beginPath();
        
        for (let x = 0; x < cx; x += 1) {
          const t = (x / cx) * 4 * Math.PI;
          let y_val = 0;
          
          switch (signalType) {
            case 'sine':
              y_val = Math.sin(freq * t);
              break;
            case 'cosine':
              y_val = Math.cos(freq * t);
              break;
            case 'square':
              y_val = Math.sign(Math.sin(freq * t));
              break;
            case 'pulse':
              y_val = (t % (2 * Math.PI / freq)) < (Math.PI / freq / 4) ? 1 : 0;
              break;
          }
          
          const y = cy - y_val * scale;
          
          if (x === 0) {
            ctx.moveTo(x, y);
          } else {
            ctx.lineTo(x, y);
          }
        }
        ctx.stroke();

        // Frequency domain (right half) - simplified representation
        ctx.strokeStyle = '#EF4444';
        ctx.lineWidth = 4;
        
        // Draw frequency spike
        const spikeX = cx + (freq / 10) * cx;
        ctx.beginPath();
        ctx.moveTo(spikeX, cy);
        ctx.lineTo(spikeX, cy - scale);
        ctx.stroke();
        
        // Labels
        ctx.fillStyle = '#F3F4F6';
        ctx.font = '12px monospace';
        ctx.fillText('Time Domain', 20, 30);
        ctx.fillText('Frequency Domain', cx + 20, 30);
      };

      const drawEpicyclesPreview = (ctx: CanvasRenderingContext2D, cx: number, cy: number, scale: number) => {
        const numCircles = Math.min(parameters.num_circles || 5, 8);
        // Use a stable time for SSR, actual animation time is handled by canvas animation loop
        const time = 0;
        
        let currentX = cx;
        let currentY = cy;
        
        // Draw epicycles
        for (let n = 1; n <= numCircles; n += 2) {
          const radius = scale * (4 / (n * Math.PI));
          const angle = n * time;
          
          // Draw circle
          ctx.strokeStyle = '#6B7280';
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.arc(currentX, currentY, radius, 0, 2 * Math.PI);
          ctx.stroke();
          
          // Draw radius line
          const nextX = currentX + radius * Math.cos(angle);
          const nextY = currentY + radius * Math.sin(angle);
          
          ctx.strokeStyle = '#F3F4F6';
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.moveTo(currentX, currentY);
          ctx.lineTo(nextX, nextY);
          ctx.stroke();
          
          // Draw dot at end
          ctx.fillStyle = n === numCircles ? '#EF4444' : '#3B82F6';
          ctx.beginPath();
          ctx.arc(nextX, nextY, 3, 0, 2 * Math.PI);
          ctx.fill();
          
          currentX = nextX;
          currentY = nextY;
        }
      };

      drawInteractivePreview();
      animationRef.current = requestAnimationFrame(() => {
        setTimeout(() => {
          if (previewMode === 'interactive') {
            drawInteractivePreview();
          }
        }, 50);
      });

      return () => {
        if (animationRef.current) {
          cancelAnimationFrame(animationRef.current);
        }
      };
    }
  }, [previewMode, scene, parameters]);

  if (!scene) {
    return (
      <div className="text-center text-gray-400 py-16">
        <div className="text-6xl mb-4">🔬</div>
        <p className="text-xl">Select a Fourier scene to begin analysis</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {/* Mode Selector */}
      <div className="flex bg-black/20 rounded-lg p-1">
        {[
          { key: 'video', label: '🎬 Video', desc: 'Rendered Animation' },
          { key: 'interactive', label: '⚡ Interactive', desc: 'Live Preview' },
          { key: 'analysis', label: '📊 Analysis', desc: 'Parameter Info' }
        ].map(mode => (
          <button
            key={mode.key}
            onClick={() => setPreviewMode(mode.key as any)}
            className={`flex-1 px-4 py-2 rounded-md text-sm font-medium transition-colors ${
              previewMode === mode.key
                ? 'bg-blue-600 text-white'
                : 'text-gray-300 hover:text-white hover:bg-white/10'
            }`}
          >
            <div>{mode.label}</div>
            <div className="text-xs opacity-75">{mode.desc}</div>
          </button>
        ))}
      </div>

      {/* Content Area */}
      <div className="bg-black rounded-lg overflow-hidden">
        {previewMode === 'video' && (
          <div className="aspect-video">
            {videoUrl ? (
              <video
                src={videoUrl}
                controls
                autoPlay
                loop
                className="w-full h-full object-cover"
              />
            ) : (
              <div className="w-full h-full flex items-center justify-center bg-gray-900">
                <div className="text-center text-gray-400">
                  {isRendering ? (
                    <>
                      <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-blue-500 mx-auto mb-4"></div>
                      <p className="text-xl">Rendering Fourier Animation...</p>
                      <p className="text-sm mt-2">Creating mathematical visualization</p>
                    </>
                  ) : (
                    <>
                      <div className="text-6xl mb-4">🌊</div>
                      <p className="text-xl mb-2">Ready to Render</p>
                      <p className="text-sm">Click a render button to generate the animation</p>
                    </>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {previewMode === 'interactive' && (
          <div className="aspect-video relative">
            <canvas
              ref={canvasRef}
              width={800}
              height={450}
              className="w-full h-full bg-gray-900"
            />
            <div className="absolute top-4 left-4 bg-black/50 backdrop-blur rounded-lg px-3 py-2">
              <p className="text-white text-sm font-medium">Interactive Preview</p>
              <p className="text-gray-300 text-xs">Updates with parameter changes</p>
            </div>
          </div>
        )}

        {previewMode === 'analysis' && (
          <div className="p-6 aspect-video overflow-y-auto">
            <h3 className="text-white text-lg font-semibold mb-4">📊 Scene Analysis</h3>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Current Parameters */}
              <div>
                <h4 className="text-blue-300 font-medium mb-3">Current Parameters</h4>
                <div className="space-y-2">
                  {scene.parameters.map(param => (
                    <div key={param.name} className="bg-white/5 rounded p-3">
                      <div className="flex justify-between items-center">
                        <span className="text-white text-sm">{param.name}</span>
                        <span className="text-blue-300 font-mono text-sm">
                          {JSON.stringify(parameters[param.name] ?? param.default)}
                        </span>
                      </div>
                      <p className="text-gray-400 text-xs mt-1">{param.description}</p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Mathematical Insights */}
              <div>
                <h4 className="text-purple-300 font-medium mb-3">Mathematical Insights</h4>
                <div className="space-y-3">
                  {scene.id.includes('series') && (
                    <div className="bg-white/5 rounded p-3">
                      <h5 className="text-white text-sm font-medium">Fourier Series</h5>
                      <p className="text-gray-300 text-xs mt-1">
                        Decomposes periodic functions into harmonic components.
                        Higher terms improve approximation accuracy.
                      </p>
                    </div>
                  )}
                  
                  {scene.id.includes('transform') && (
                    <div className="bg-white/5 rounded p-3">
                      <h5 className="text-white text-sm font-medium">Fourier Transform</h5>
                      <p className="text-gray-300 text-xs mt-1">
                        Maps time domain signals to frequency domain.
                        Reveals spectral content and phase information.
                      </p>
                    </div>
                  )}

                  {scene.id.includes('epicycles') && (
                    <div className="bg-white/5 rounded p-3">
                      <h5 className="text-white text-sm font-medium">Epicycles</h5>
                      <p className="text-gray-300 text-xs mt-1">
                        Visual representation using rotating circles.
                        Each circle represents a harmonic frequency.
                      </p>
                    </div>
                  )}

                  <div className="bg-gradient-to-r from-blue-500/10 to-purple-500/10 rounded p-3 border border-blue-500/20">
                    <h5 className="text-white text-sm font-medium">Key Frequencies</h5>
                    <div className="mt-2 space-y-1">
                      {parameters.frequency && (
                        <p className="text-blue-300 text-xs">
                          Fundamental: {parameters.frequency} Hz
                        </p>
                      )}
                      {parameters.num_terms && (
                        <p className="text-purple-300 text-xs">
                          Harmonics: {parameters.num_terms} terms
                        </p>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Status Bar */}
      <div className="bg-black/20 rounded-lg px-4 py-2 flex items-center justify-between text-sm">
        <div className="flex items-center space-x-4">
          <span className="text-gray-300">Scene: <span className="text-white">{scene.name}</span></span>
          <span className="text-gray-300">Mode: <span className="text-blue-300">{previewMode}</span></span>
        </div>
        <div className="flex items-center space-x-2">
          {isRendering && (
            <>
              <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              <span className="text-green-400">Rendering</span>
            </>
          )}
          {videoUrl && !isRendering && (
            <>
              <div className="w-2 h-2 bg-blue-500 rounded-full"></div>
              <span className="text-blue-400">Ready</span>
            </>
          )}
        </div>
      </div>
    </div>
  );
}