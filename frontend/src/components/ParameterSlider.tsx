'use client';

import { SceneParameter } from '@/lib/api';

interface ParameterSliderProps {
  parameter: SceneParameter;
  value: number;
  onChange: (value: number) => void;
}

export default function ParameterSlider({ parameter, value, onChange }: ParameterSliderProps) {
  const min = parameter.min ?? 0;
  const max = parameter.max ?? 10;
  const step = (max - min) / 100;
  const percentage = ((value - min) / (max - min)) * 100;

  return (
    <div className="space-y-3 p-4 bg-gray-700/50 rounded-lg">
      <div className="flex justify-between items-center">
        <label className="text-sm font-medium text-white">{parameter.name}</label>
        <span className="text-sm font-mono bg-gray-900 px-2 py-1 rounded text-purple-400">
          {value.toFixed(2)}
        </span>
      </div>
      <div className="relative">
        <input
          type="range"
          min={min}
          max={max}
          step={step}
          value={value}
          onChange={(e) => onChange(parseFloat(e.target.value))}
          className="w-full h-2 bg-gray-600 rounded-lg appearance-none cursor-pointer slider"
          style={{
            background: `linear-gradient(to right, #3B82F6 0%, #8B5CF6 ${percentage}%, #4B5563 ${percentage}%, #4B5563 100%)`
          }}
        />
      </div>
      <div className="flex justify-between items-center text-xs text-gray-400">
        <span>{min}</span>
        <p className="text-center px-2">{parameter.description}</p>
        <span>{max}</span>
      </div>
    </div>
  );
}