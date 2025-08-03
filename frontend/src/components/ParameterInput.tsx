'use client';

import { SceneParameter } from '@/lib/api';

interface ParameterInputProps {
  parameter: SceneParameter;
  value: any;
  onChange: (value: any) => void;
}

export default function ParameterInput({ parameter, value, onChange }: ParameterInputProps) {
  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const inputValue = e.target.value;
    
    if (parameter.type === 'string') {
      onChange(inputValue);
    } else if (parameter.type === 'array') {
      try {
        const parsed = JSON.parse(inputValue);
        if (Array.isArray(parsed)) {
          onChange(parsed);
        }
      } catch {
        // Invalid JSON, keep as string for now
      }
    }
  };

  const displayValue = parameter.type === 'array' ? JSON.stringify(value) : value;

  return (
    <div className="space-y-3 p-4 bg-gray-700/50 rounded-lg">
      <label className="text-sm font-medium text-white">{parameter.name}</label>
      <input
        type="text"
        value={displayValue}
        onChange={handleChange}
        className="w-full px-4 py-2 bg-gray-900 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-purple-500 transition-colors"
        placeholder={parameter.description}
      />
      <p className="text-xs text-gray-400">{parameter.description}</p>
    </div>
  );
}