'use client';

import { useState, useEffect, useCallback, useRef } from 'react';
import { useDebouncedCallback } from 'use-debounce';
import { createStableIdGenerator, createDeterministicColors } from '@/utils/hydration-safe';

interface HarmonicData {
  id: number;
  frequency: number;
  amplitude: number;
  phase: number;
  enabled: boolean;
  color: string;
}

interface HarmonicMixerProps {
  onHarmonicsChange: (harmonics: HarmonicData[], fundamentalFreq: number) => void;
  maxHarmonics?: number;
  fundamentalFreq?: number;
}

// Generate deterministic colors for harmonics (hydration-safe)
const HARMONIC_COLORS = createDeterministicColors(8, 42); // Use seed 42 for harmonics

export const HarmonicMixer: React.FC<HarmonicMixerProps> = ({
  onHarmonicsChange,
  maxHarmonics = 8,
  fundamentalFreq: initialFundamental = 1
}) => {
  const [fundamentalFreq, setFundamentalFreq] = useState(initialFundamental);
  const generateId = createStableIdGenerator('harmonic', 100); // Hydration-safe ID generator
  const [harmonics, setHarmonics] = useState<HarmonicData[]>([
    {
      id: 1,
      frequency: 1,
      amplitude: 1.0,
      phase: 0,
      enabled: true,
      color: HARMONIC_COLORS[0]
    }
  ]);

  // Debounced callback to avoid excessive API calls
  const debouncedUpdate = useDebouncedCallback(
    (updatedHarmonics: HarmonicData[], freq: number) => {
      onHarmonicsChange(updatedHarmonics, freq);
    },
    300
  );

  useEffect(() => {
    debouncedUpdate(harmonics, fundamentalFreq);
  }, [harmonics, fundamentalFreq, debouncedUpdate]);

  const addHarmonic = () => {
    if (harmonics.length >= maxHarmonics) return;
    
    const nextOddHarmonic = harmonics.length === 0 ? 1 : 
      Math.max(...harmonics.map(h => h.frequency)) + 2;
    
    const newHarmonic: HarmonicData = {
      id: parseInt(generateId().split('_')[1]),
      frequency: nextOddHarmonic,
      amplitude: 1 / nextOddHarmonic, // Decreasing amplitude for higher harmonics
      phase: 0,
      enabled: true,
      color: HARMONIC_COLORS[harmonics.length % HARMONIC_COLORS.length]
    };

    setHarmonics(prev => [...prev, newHarmonic]);
  };

  const removeHarmonic = (id: number) => {
    setHarmonics(prev => prev.filter(h => h.id !== id));
  };

  const updateHarmonic = (id: number, field: keyof HarmonicData, value: any) => {
    setHarmonics(prev => prev.map(h => 
      h.id === id ? { ...h, [field]: value } : h
    ));
  };

  const loadPreset = (presetName: string) => {
    let presetHarmonics: Partial<HarmonicData>[] = [];
    
    switch (presetName) {
      case 'square':
        presetHarmonics = [
          { frequency: 1, amplitude: 1.0, phase: 0 },
          { frequency: 3, amplitude: 0.33, phase: 0 },
          { frequency: 5, amplitude: 0.2, phase: 0 },
          { frequency: 7, amplitude: 0.14, phase: 0 }
        ];
        break;
      case 'sawtooth':
        presetHarmonics = [
          { frequency: 1, amplitude: 1.0, phase: 0 },
          { frequency: 2, amplitude: 0.5, phase: 180 },
          { frequency: 3, amplitude: 0.33, phase: 0 },
          { frequency: 4, amplitude: 0.25, phase: 180 }
        ];
        break;
      case 'triangle':
        presetHarmonics = [
          { frequency: 1, amplitude: 1.0, phase: 0 },
          { frequency: 3, amplitude: 0.11, phase: 180 },
          { frequency: 5, amplitude: 0.04, phase: 0 },
          { frequency: 7, amplitude: 0.02, phase: 180 }
        ];
        break;
      case 'sine':
      default:
        presetHarmonics = [
          { frequency: 1, amplitude: 1.0, phase: 0 }
        ];
        break;
    }

    const newHarmonics: HarmonicData[] = presetHarmonics.map((preset, index) => ({
      id: parseInt(generateId().split('_')[1]),
      frequency: preset.frequency!,
      amplitude: preset.amplitude!,
      phase: preset.phase!,
      enabled: true,
      color: HARMONIC_COLORS[index % HARMONIC_COLORS.length]
    }));

    setHarmonics(newHarmonics);
  };

  const resetHarmonics = () => {
    setHarmonics([{
      id: parseInt(generateId().split('_')[1]),
      frequency: 1,
      amplitude: 1.0,
      phase: 0,
      enabled: true,
      color: HARMONIC_COLORS[0]
    }]);
    setFundamentalFreq(1);
  };

  return (
    <div className="harmonic-mixer bg-white/5 rounded-lg p-4 space-y-4">
      {/* Fundamental Frequency Control */}
      <div className="fundamental-control">
        <label className="block text-white font-semibold mb-2">
          🎵 Fundamental Frequency
        </label>
        <div className="flex items-center space-x-3">
          <input
            type="range"
            min="0.1"
            max="5"
            step="0.1"
            value={fundamentalFreq}
            onChange={(e) => setFundamentalFreq(parseFloat(e.target.value))}
            className="flex-1 h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
          />
          <span className="text-white font-mono min-w-[3rem]">
            {fundamentalFreq.toFixed(1)} Hz
          </span>
        </div>
      </div>

      {/* Wave Shape Presets */}
      <div className="preset-controls">
        <label className="block text-white font-semibold mb-2">
          🌊 Quick Shapes
        </label>
        <div className="flex flex-wrap gap-2">
          {[
            { name: 'sine', emoji: '🌊', label: 'Sine' },
            { name: 'square', emoji: '⬜', label: 'Square' },
            { name: 'triangle', emoji: '📐', label: 'Triangle' },
            { name: 'sawtooth', emoji: '🔺', label: 'Sawtooth' }
          ].map(preset => (
            <button
              key={preset.name}
              onClick={() => loadPreset(preset.name)}
              className="bg-blue-600 hover:bg-blue-700 text-white px-3 py-1 rounded-md text-sm transition-colors flex items-center space-x-1"
            >
              <span>{preset.emoji}</span>
              <span>{preset.label}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Harmonics List */}
      <div className="harmonics-list">
        <div className="flex items-center justify-between mb-3">
          <label className="text-white font-semibold">
            🎛️ Harmonic Components
          </label>
          <div className="flex space-x-2">
            <button
              onClick={addHarmonic}
              disabled={harmonics.length >= maxHarmonics}
              className="bg-green-600 hover:bg-green-700 disabled:bg-gray-600 text-white px-2 py-1 rounded text-sm transition-colors"
            >
              + Add
            </button>
            <button
              onClick={resetHarmonics}
              className="bg-red-600 hover:bg-red-700 text-white px-2 py-1 rounded text-sm transition-colors"
            >
              🔄 Reset
            </button>
          </div>
        </div>

        <div className="space-y-3 max-h-96 overflow-y-auto">
          {harmonics.map((harmonic, index) => (
            <div
              key={harmonic.id}
              className="harmonic-control bg-black/20 rounded-lg p-3 border border-white/10"
            >
              <div className="flex items-center justify-between mb-2">
                <div className="flex items-center space-x-2">
                  <div 
                    className="w-4 h-4 rounded-full"
                    style={{ backgroundColor: harmonic.color }}
                  />
                  <span className="text-white font-semibold">
                    Harmonic {harmonic.frequency}
                  </span>
                </div>
                <div className="flex items-center space-x-2">
                  <label className="flex items-center">
                    <input
                      type="checkbox"
                      checked={harmonic.enabled}
                      onChange={(e) => updateHarmonic(harmonic.id, 'enabled', e.target.checked)}
                      className="mr-1"
                    />
                    <span className="text-white text-sm">ON</span>
                  </label>
                  {harmonics.length > 1 && (
                    <button
                      onClick={() => removeHarmonic(harmonic.id)}
                      className="text-red-400 hover:text-red-300 text-sm"
                    >
                      ✕
                    </button>
                  )}
                </div>
              </div>

              {/* Amplitude Control */}
              <div className="mb-2">
                <label className="block text-gray-300 text-sm mb-1">
                  Amplitude: {harmonic.amplitude.toFixed(2)}
                </label>
                <input
                  type="range"
                  min="0"
                  max="2"
                  step="0.01"
                  value={harmonic.amplitude}
                  onChange={(e) => updateHarmonic(harmonic.id, 'amplitude', parseFloat(e.target.value))}
                  className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
                  disabled={!harmonic.enabled}
                />
              </div>

              {/* Phase Control */}
              <div className="mb-2">
                <label className="block text-gray-300 text-sm mb-1">
                  Phase: {harmonic.phase}°
                </label>
                <div className="flex items-center space-x-2">
                  <input
                    type="range"
                    min="0"
                    max="360"
                    step="15"
                    value={harmonic.phase}
                    onChange={(e) => updateHarmonic(harmonic.id, 'phase', parseInt(e.target.value))}
                    className="flex-1 h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
                    disabled={!harmonic.enabled}
                  />
                  <div className="phase-wheel w-8 h-8 relative">
                    <svg viewBox="0 0 32 32" className="w-full h-full">
                      <circle cx="16" cy="16" r="14" fill="none" stroke="white" strokeWidth="1" opacity="0.3"/>
                      <line
                        x1="16" y1="16"
                        x2={16 + 12 * Math.cos((harmonic.phase - 90) * Math.PI / 180)}
                        y2={16 + 12 * Math.sin((harmonic.phase - 90) * Math.PI / 180)}
                        stroke={harmonic.color}
                        strokeWidth="2"
                        opacity={harmonic.enabled ? 1 : 0.3}
                      />
                    </svg>
                  </div>
                </div>
              </div>

              {/* Frequency Control (for custom harmonics) */}
              {harmonic.frequency !== 1 && (
                <div>
                  <label className="block text-gray-300 text-sm mb-1">
                    Frequency Multiplier: {harmonic.frequency}
                  </label>
                  <input
                    type="range"
                    min="1"
                    max="16"
                    step="1"
                    value={harmonic.frequency}
                    onChange={(e) => updateHarmonic(harmonic.id, 'frequency', parseInt(e.target.value))}
                    className="w-full h-2 bg-white/20 rounded-lg appearance-none cursor-pointer slider"
                    disabled={!harmonic.enabled}
                  />
                </div>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* Summary */}
      <div className="summary bg-black/20 rounded-lg p-3 border border-white/10">
        <div className="text-white text-sm">
          <span className="font-semibold">Active Harmonics:</span> {harmonics.filter(h => h.enabled).length}
          <span className="ml-4 font-semibold">Total Components:</span> {harmonics.length}
        </div>
      </div>
    </div>
  );
};