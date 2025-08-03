'use client';

import { useState, useEffect, useCallback } from 'react';
import { HarmonicMixer } from './HarmonicMixer';
import LoadingSpinner from '@/components/LoadingSpinner';

interface HarmonicData {
  id: number;
  frequency: number;
  amplitude: number;
  phase: number;
  enabled: boolean;
  color: string;
}

interface VisualizationMode {
  id: string;
  name: string;
  emoji: string;
  description: string;
}

interface InteractiveParameterPanelProps {
  onRender: (params: any, quality?: string, preview?: boolean) => void;
  isRendering: boolean;
  autoUpdate?: boolean;
}

const VISUALIZATION_MODES: VisualizationMode[] = [
  {
    id: 'synthesis',
    name: 'Wave Synthesis',
    emoji: '🌊',
    description: 'Build complex waves from harmonic components'
  },
  {
    id: 'epicycles',
    name: 'Epicycles',
    emoji: '⚙️',
    description: 'Rotating circles that trace the waveform'
  },
  {
    id: 'spectrum',
    name: 'Frequency Spectrum',
    emoji: '📊',
    description: 'View frequency domain representation'
  },
  {
    id: 'transform_pairs',
    name: 'Transform Pairs',
    emoji: '↔️',
    description: 'Time domain ↔ Frequency domain'
  }
];

const QUALITY_OPTIONS = [
  { value: 'low_quality', label: '⚡ Fast Preview', description: 'Quick render for testing' },
  { value: 'medium_quality', label: '🎬 Standard HD', description: 'Good quality, moderate speed' },
  { value: 'high_quality', label: '💎 High Quality', description: 'Best quality, slower render' }
];

export const InteractiveParameterPanel: React.FC<InteractiveParameterPanelProps> = ({
  onRender,
  isRendering,
  autoUpdate = true
}) => {
  const [selectedMode, setSelectedMode] = useState<string>('synthesis');
  const [selectedQuality, setSelectedQuality] = useState<string>('medium_quality');
  const [harmonics, setHarmonics] = useState<HarmonicData[]>([]);
  const [fundamentalFreq, setFundamentalFreq] = useState(1);
  const [animationSpeed, setAnimationSpeed] = useState(1);
  const [showComponents, setShowComponents] = useState(true);
  const [showSum, setShowSum] = useState(true);
  const [traceLength, setTraceLength] = useState(100);
  const [duration, setDuration] = useState(8);

  const buildRenderParams = useCallback(() => {
    const enabledHarmonics = harmonics.filter(h => h.enabled);
    
    switch (selectedMode) {
      case 'synthesis':
        return {
          scene_type: 'interactive_synthesis',
          fundamental_freq: fundamentalFreq,
          harmonics: enabledHarmonics.map(h => h.frequency),
          amplitudes: enabledHarmonics.map(h => h.amplitude),
          phases: enabledHarmonics.map(h => h.phase),
          show_components: showComponents,
          show_sum: showSum,
          duration: duration,
          animation_speed: animationSpeed
        };
      
      case 'epicycles':
        return {
          scene_type: 'epicycles',
          num_circles: enabledHarmonics.length,
          coefficients: enabledHarmonics.map(h => ({
            magnitude: h.amplitude,
            frequency: h.frequency,
            phase: h.phase * Math.PI / 180 // Convert to radians
          })),
          speed: animationSpeed,
          trace_length: traceLength,
          duration: duration
        };
      
      case 'spectrum':
        return {
          scene_type: 'frequency_spectrum',
          fundamental_freq: fundamentalFreq,
          harmonics: enabledHarmonics.map(h => h.frequency),
          amplitudes: enabledHarmonics.map(h => h.amplitude),
          show_phase: true,
          duration: duration
        };
      
      case 'transform_pairs':
        return {
          scene_type: 'transform_visualization',
          signal_components: enabledHarmonics.map(h => ({
            frequency: h.frequency * fundamentalFreq,
            amplitude: h.amplitude,
            phase: h.phase
          })),
          duration: duration
        };
      
      default:
        return {};
    }
  }, [harmonics, selectedMode, fundamentalFreq, showComponents, showSum, duration, animationSpeed, traceLength]);

  const handleAutoRender = useCallback(() => {
    if (harmonics.length === 0) return;
    
    const params = buildRenderParams();
    onRender(params, 'low_quality', true); // Auto-render with low quality preview
  }, [harmonics, buildRenderParams, onRender]);

  // Auto-render when parameters change (if enabled)
  useEffect(() => {
    if (autoUpdate && harmonics.length > 0 && !isRendering) {
      const timer = setTimeout(() => {
        handleAutoRender();
      }, 1000); // 1 second delay for auto-render

      return () => clearTimeout(timer);
    }
  }, [harmonics, fundamentalFreq, selectedMode, autoUpdate, isRendering, handleAutoRender]);

  const handleHarmonicsChange = (newHarmonics: HarmonicData[], newFundamentalFreq: number) => {
    setHarmonics(newHarmonics);
    setFundamentalFreq(newFundamentalFreq);
  };

  const handleManualRender = (quality?: string, preview?: boolean) => {
    const params = buildRenderParams();
    onRender(params, quality || selectedQuality, preview);
  };


  const getModeSpecificControls = () => {
    switch (selectedMode) {
      case 'synthesis':
        return (
          <div className="mode-controls space-y-3">
            <div className="flex items-center justify-between">
              <label className="text-white text-sm">Show Individual Components</label>
              <input
                type="checkbox"
                checked={showComponents}
                onChange={(e) => setShowComponents(e.target.checked)}
                className="rounded"
              />
            </div>
            <div className="flex items-center justify-between">
              <label className="text-white text-sm">Show Combined Wave</label>
              <input
                type="checkbox"
                checked={showSum}
                onChange={(e) => setShowSum(e.target.checked)}
                className="rounded"
              />
            </div>
          </div>
        );
      
      case 'epicycles':
        return (
          <div className="mode-controls space-y-3">
            <div>
              <label className="block text-white text-sm mb-1">
                Trace Length: {traceLength}
              </label>
              <input
                type="range"
                min="50"
                max="300"
                value={traceLength}
                onChange={(e) => setTraceLength(parseInt(e.target.value))}
                className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
              />
            </div>
          </div>
        );
      
      default:
        return null;
    }
  };

  return (
    <div className="interactive-parameter-panel space-y-6">
      {/* Visualization Mode Selection */}
      <div className="visualization-modes">
        <label className="block text-white font-semibold mb-3">
          🎨 Visualization Mode
        </label>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          {VISUALIZATION_MODES.map(mode => (
            <button
              key={mode.id}
              onClick={() => setSelectedMode(mode.id)}
              className={`p-3 rounded-lg border transition-all text-left ${
                selectedMode === mode.id
                  ? 'bg-blue-600 border-blue-400 text-white'
                  : 'bg-white/5 border-white/20 text-gray-300 hover:bg-white/10'
              }`}
            >
              <div className="flex items-center space-x-2 mb-1">
                <span className="text-lg">{mode.emoji}</span>
                <span className="font-medium">{mode.name}</span>
              </div>
              <p className="text-xs opacity-80">{mode.description}</p>
            </button>
          ))}
        </div>
      </div>

      {/* Harmonic Mixer */}
      <HarmonicMixer
        onHarmonicsChange={handleHarmonicsChange}
        maxHarmonics={16}
        fundamentalFreq={fundamentalFreq}
      />

      {/* General Animation Controls */}
      <div className="animation-controls bg-white/5 rounded-lg p-4 space-y-4">
        <h3 className="text-white font-semibold">⚙️ Animation Settings</h3>
        
        <div>
          <label className="block text-white text-sm mb-1">
            Animation Speed: {animationSpeed.toFixed(1)}x
          </label>
          <input
            type="range"
            min="0.1"
            max="3"
            step="0.1"
            value={animationSpeed}
            onChange={(e) => setAnimationSpeed(parseFloat(e.target.value))}
            className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
          />
        </div>

        <div>
          <label className="block text-white text-sm mb-1">
            Duration: {duration}s
          </label>
          <input
            type="range"
            min="4"
            max="20"
            step="1"
            value={duration}
            onChange={(e) => setDuration(parseInt(e.target.value))}
            className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
          />
        </div>

        {/* Mode-specific controls */}
        {getModeSpecificControls()}
      </div>

      {/* Quality Selection */}
      <div className="quality-selection bg-white/5 rounded-lg p-4">
        <h3 className="text-white font-semibold mb-3">🎬 Render Quality</h3>
        <div className="space-y-2">
          {QUALITY_OPTIONS.map(option => (
            <label key={option.value} className="flex items-center space-x-3 cursor-pointer">
              <input
                type="radio"
                name="quality"
                value={option.value}
                checked={selectedQuality === option.value}
                onChange={(e) => setSelectedQuality(e.target.value)}
                className="text-blue-600"
              />
              <div>
                <span className="text-white font-medium">{option.label}</span>
                <p className="text-gray-400 text-xs">{option.description}</p>
              </div>
            </label>
          ))}
        </div>
      </div>

      {/* Auto Update Toggle */}
      <div className="auto-update bg-white/5 rounded-lg p-4">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-white font-semibold">⚡ Auto Preview</h3>
            <p className="text-gray-400 text-sm">Automatically render low-quality previews</p>
          </div>
          <input
            type="checkbox"
            checked={autoUpdate}
            onChange={(e) => {
              // This would need to be passed up to parent component
              console.log('Auto update toggled:', e.target.checked);
            }}
            className="rounded scale-110"
          />
        </div>
      </div>

      {/* Render Buttons */}
      <div className="render-controls bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg p-4">
        <div className="flex flex-col sm:flex-row gap-3">
          <button
            onClick={() => handleManualRender('low_quality', true)}
            disabled={isRendering || harmonics.length === 0}
            className="flex-1 bg-white/20 hover:bg-white/30 disabled:bg-gray-600 text-white py-3 px-4 rounded-lg transition-colors font-semibold flex items-center justify-center space-x-2"
          >
            {isRendering ? (
              <>
                <LoadingSpinner />
                <span>Rendering...</span>
              </>
            ) : (
              <>
                <span>⚡</span>
                <span>Quick Preview</span>
              </>
            )}
          </button>
          
          <button
            onClick={() => handleManualRender()}
            disabled={isRendering || harmonics.length === 0}
            className="flex-1 bg-white/30 hover:bg-white/40 disabled:bg-gray-600 text-white py-3 px-4 rounded-lg transition-colors font-semibold flex items-center justify-center space-x-2"
          >
            {isRendering ? (
              <>
                <LoadingSpinner />
                <span>Rendering...</span>
              </>
            ) : (
              <>
                <span>🎬</span>
                <span>Render {selectedQuality.replace('_', ' ')}</span>
              </>
            )}
          </button>
        </div>
        
        {harmonics.length === 0 && (
          <p className="text-white/70 text-sm mt-2 text-center">
            Add harmonics to enable rendering
          </p>
        )}
      </div>

      {/* Status Display */}
      <div className="status-display bg-black/20 rounded-lg p-3 border border-white/10">
        <div className="text-white text-sm space-y-1">
          <div className="flex justify-between">
            <span>Mode:</span>
            <span className="font-mono">
              {VISUALIZATION_MODES.find(m => m.id === selectedMode)?.name}
            </span>
          </div>
          <div className="flex justify-between">
            <span>Active Harmonics:</span>
            <span className="font-mono">
              {harmonics.filter(h => h.enabled).length}/{harmonics.length}
            </span>
          </div>
          <div className="flex justify-between">
            <span>Fundamental:</span>
            <span className="font-mono">{fundamentalFreq.toFixed(1)} Hz</span>
          </div>
          <div className="flex justify-between">
            <span>Quality:</span>
            <span className="font-mono">{selectedQuality.replace('_', ' ')}</span>
          </div>
        </div>
      </div>
    </div>
  );
};