'use client';

import { useState } from 'react';
import { Scene, SceneParameter } from '@/types';

interface FourierControlPanelProps {
  scene: Scene;
  parameters: Record<string, any>;
  onParameterChange: (name: string, value: any) => void;
  onRender: (quality?: string, preview?: boolean) => void;
  isRendering: boolean;
}

export function FourierControlPanel({
  scene,
  parameters,
  onParameterChange,
  onRender,
  isRendering
}: FourierControlPanelProps) {
  const [autoPreview, setAutoPreview] = useState(false);

  const handleParameterChange = (name: string, value: any) => {
    onParameterChange(name, value);
    
    // Auto-preview if enabled (with debounce)
    if (autoPreview && !isRendering) {
      setTimeout(() => {
        onRender('low_quality', true);
      }, 500);
    }
  };

  const renderParameterControl = (param: SceneParameter) => {
    const value = parameters[param.name] ?? param.default;

    const getIcon = (paramName: string, paramType: string) => {
      if (paramName.includes('frequency') || paramName.includes('freq')) return '📻';
      if (paramName.includes('amplitude') || paramName.includes('amp')) return '📊';
      if (paramName.includes('phase')) return '🔄';
      if (paramName.includes('num') || paramName.includes('terms')) return '#️⃣';
      if (paramName.includes('speed')) return '⚡';
      if (paramName.includes('color')) return '🎨';
      if (paramType === 'boolean') return '🔘';
      if (paramType === 'array') return '📋';
      return '⚙️';
    };

    switch (param.type) {
      case 'float':
        return (
          <div key={param.name} className="space-y-2">
            <div className="flex items-center justify-between">
              <label className="text-white text-sm font-medium flex items-center gap-2">
                <span>{getIcon(param.name, param.type)}</span>
                {param.name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </label>
              <span className="text-blue-300 text-sm font-mono">
                {typeof value === 'number' ? value.toFixed(2) : value}
              </span>
            </div>
            <input
              type="range"
              min={param.min ?? 0}
              max={param.max ?? 10}
              step={param.max && param.max <= 1 ? 0.01 : 0.1}
              value={value}
              onChange={(e) => handleParameterChange(param.name, parseFloat(e.target.value))}
              className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer slider"
            />
            <p className="text-xs text-gray-400">{param.description}</p>
          </div>
        );

      case 'boolean':
        return (
          <div key={param.name} className="space-y-2">
            <div className="flex items-center justify-between">
              <label className="text-white text-sm font-medium flex items-center gap-2">
                <span>{getIcon(param.name, param.type)}</span>
                {param.name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </label>
              <button
                onClick={() => handleParameterChange(param.name, !value)}
                className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 ${
                  value ? 'bg-blue-600' : 'bg-gray-600'
                }`}
              >
                <span
                  className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
                    value ? 'translate-x-6' : 'translate-x-1'
                  }`}
                />
              </button>
            </div>
            <p className="text-xs text-gray-400">{param.description}</p>
          </div>
        );

      case 'string':
        if (param.name.includes('color')) {
          return (
            <div key={param.name} className="space-y-2">
              <label className="text-white text-sm font-medium flex items-center gap-2">
                <span>{getIcon(param.name, param.type)}</span>
                {param.name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </label>
              <div className="flex items-center gap-2">
                <input
                  type="color"
                  value={value || param.default}
                  onChange={(e) => handleParameterChange(param.name, e.target.value)}
                  className="w-12 h-8 rounded border-2 border-gray-600 cursor-pointer"
                />
                <input
                  type="text"
                  value={value || param.default}
                  onChange={(e) => handleParameterChange(param.name, e.target.value)}
                  className="flex-1 bg-gray-700 text-white px-3 py-1 rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm"
                />
              </div>
              <p className="text-xs text-gray-400">{param.description}</p>
            </div>
          );
        } else {
          // Handle string dropdowns for specific parameters
          const getOptions = (paramName: string) => {
            if (paramName.includes('signal_type')) {
              return ['sine', 'cosine', 'square', 'pulse'];
            }
            if (paramName.includes('transform_type')) {
              return ['gaussian', 'rect', 'delta'];
            }
            if (paramName.includes('riemann_type')) {
              return ['left', 'right', 'midpoint'];
            }
            return [];
          };

          const options = getOptions(param.name);
          
          if (options.length > 0) {
            return (
              <div key={param.name} className="space-y-2">
                <label className="text-white text-sm font-medium flex items-center gap-2">
                  <span>{getIcon(param.name, param.type)}</span>
                  {param.name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
                </label>
                <select
                  value={value || param.default}
                  onChange={(e) => handleParameterChange(param.name, e.target.value)}
                  className="w-full bg-gray-700 text-white px-3 py-2 rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
                >
                  {options.map(option => (
                    <option key={option} value={option}>
                      {option.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
                    </option>
                  ))}
                </select>
                <p className="text-xs text-gray-400">{param.description}</p>
              </div>
            );
          }

          return (
            <div key={param.name} className="space-y-2">
              <label className="text-white text-sm font-medium flex items-center gap-2">
                <span>{getIcon(param.name, param.type)}</span>
                {param.name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </label>
              <input
                type="text"
                value={value || param.default}
                onChange={(e) => handleParameterChange(param.name, e.target.value)}
                className="w-full bg-gray-700 text-white px-3 py-2 rounded border border-gray-600 focus:border-blue-500 focus:outline-none"
              />
              <p className="text-xs text-gray-400">{param.description}</p>
            </div>
          );
        }

      case 'array':
        return (
          <div key={param.name} className="space-y-2">
            <label className="text-white text-sm font-medium flex items-center gap-2">
              <span>{getIcon(param.name, param.type)}</span>
              {param.name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
            </label>
            <textarea
              value={JSON.stringify(value || param.default)}
              onChange={(e) => {
                try {
                  const parsed = JSON.parse(e.target.value);
                  handleParameterChange(param.name, parsed);
                } catch {
                  // Invalid JSON, don't update
                }
              }}
              className="w-full bg-gray-700 text-white px-3 py-2 rounded border border-gray-600 focus:border-blue-500 focus:outline-none text-sm font-mono"
              rows={2}
            />
            <p className="text-xs text-gray-400">{param.description}</p>
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div className="space-y-4">
      {/* Auto-preview toggle */}
      <div className="flex items-center justify-between bg-black/20 rounded-lg p-3">
        <span className="text-white text-sm">🔄 Auto Preview</span>
        <button
          onClick={() => setAutoPreview(!autoPreview)}
          className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 ${
            autoPreview ? 'bg-green-600' : 'bg-gray-600'
          }`}
        >
          <span
            className={`inline-block h-4 w-4 transform rounded-full bg-white transition-transform ${
              autoPreview ? 'translate-x-6' : 'translate-x-1'
            }`}
          />
        </button>
      </div>

      {/* Parameter Controls */}
      <div className="space-y-4">
        {scene.parameters.map(renderParameterControl)}
      </div>

      {/* Render Buttons */}
      <div className="space-y-2 pt-4 border-t border-gray-600">
        <button
          onClick={() => onRender('low_quality', true)}
          disabled={isRendering}
          className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white py-2 px-4 rounded-lg transition-colors font-medium"
        >
          {isRendering ? '⏳ Rendering...' : '⚡ Quick Preview'}
        </button>
        <button
          onClick={() => onRender('medium_quality', false)}
          disabled={isRendering}
          className="w-full bg-purple-600 hover:bg-purple-700 disabled:bg-gray-600 text-white py-2 px-4 rounded-lg transition-colors font-medium"
        >
          {isRendering ? '⏳ Rendering...' : '🎬 Render HD'}
        </button>
        <button
          onClick={() => onRender('high_quality', false)}
          disabled={isRendering}
          className="w-full bg-pink-600 hover:bg-pink-700 disabled:bg-gray-600 text-white py-2 px-4 rounded-lg transition-colors font-medium"
        >
          {isRendering ? '⏳ Rendering...' : '💎 Ultra HD'}
        </button>
      </div>

      {/* Reset Parameters */}
      <button
        onClick={() => {
          const defaultParams: Record<string, any> = {};
          scene.parameters.forEach(param => {
            defaultParams[param.name] = param.default;
          });
          Object.entries(defaultParams).forEach(([name, value]) => {
            onParameterChange(name, value);
          });
        }}
        className="w-full bg-gray-600 hover:bg-gray-700 text-white py-2 px-4 rounded-lg transition-colors text-sm"
      >
        🔄 Reset to Defaults
      </button>
    </div>
  );
}

// Custom CSS for the slider
const sliderCSS = `
.slider::-webkit-slider-thumb {
  appearance: none;
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #3B82F6;
  cursor: pointer;
  border: 2px solid #1E293B;
}

.slider::-moz-range-thumb {
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #3B82F6;
  cursor: pointer;
  border: 2px solid #1E293B;
}
`;