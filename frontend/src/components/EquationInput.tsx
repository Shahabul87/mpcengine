'use client';

import { useState } from 'react';

interface EquationInputProps {
  label: string;
  value: string;
  onChange: (value: string) => void;
  placeholder?: string;
  suggestions?: string[];
}

export default function EquationInput({
  label,
  value,
  onChange,
  placeholder,
  suggestions = [],
}: EquationInputProps) {
  const [showSuggestions, setShowSuggestions] = useState(false);

  const commonFunctions = [
    { symbol: 'x²', insert: 'x**2' },
    { symbol: 'x³', insert: 'x**3' },
    { symbol: '√x', insert: 'sqrt(x)' },
    { symbol: 'sin(x)', insert: 'sin(x)' },
    { symbol: 'cos(x)', insert: 'cos(x)' },
    { symbol: 'tan(x)', insert: 'tan(x)' },
    { symbol: 'eˣ', insert: 'exp(x)' },
    { symbol: 'ln(x)', insert: 'log(x)' },
    { symbol: '1/x', insert: '1/x' },
    { symbol: 'π', insert: 'pi' },
  ];

  const insertFunction = (func: string) => {
    onChange(value + func);
  };

  return (
    <div>
      <label className="block text-sm font-medium text-gray-300 mb-1">
        {label}
      </label>
      <div className="relative">
        <input
          type="text"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onFocus={() => setShowSuggestions(true)}
          onBlur={() => setTimeout(() => setShowSuggestions(false), 200)}
          placeholder={placeholder}
          className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-blue-500 font-mono"
        />
        
        {/* Quick Insert Buttons */}
        <div className="flex flex-wrap gap-1 mt-2">
          {commonFunctions.map((func) => (
            <button
              key={func.symbol}
              type="button"
              onClick={() => insertFunction(func.insert)}
              className="px-2 py-1 text-xs bg-gray-700 hover:bg-gray-600 text-gray-300 rounded transition-colors"
            >
              {func.symbol}
            </button>
          ))}
        </div>

        {/* Function Reference */}
        <div className="mt-2 text-xs text-gray-500">
          <details>
            <summary className="cursor-pointer hover:text-gray-400">Function Reference</summary>
            <div className="mt-2 p-2 bg-gray-800 rounded">
              <div className="grid grid-cols-2 gap-1">
                <div>• Powers: x**n</div>
                <div>• Square root: sqrt(x)</div>
                <div>• Trig: sin(x), cos(x), tan(x)</div>
                <div>• Inverse trig: asin(x), acos(x)</div>
                <div>• Exponential: exp(x)</div>
                <div>• Logarithm: log(x)</div>
                <div>• Absolute: abs(x)</div>
                <div>• Constants: pi, e</div>
              </div>
            </div>
          </details>
        </div>
      </div>
    </div>
  );
}