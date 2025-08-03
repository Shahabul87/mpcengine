'use client';

import { useAnimationStore } from '@/store/animationStore';
import ParameterSlider from './ParameterSlider';
import ParameterInput from './ParameterInput';

export default function ParameterControls() {
  const { selectedScene, parameters, setParameter, resetParameters } = useAnimationStore();

  if (!selectedScene) return null;

  return (
    <div className="space-y-6">
      {selectedScene.parameters.map((param) => {
        const value = parameters[param.name] ?? param.default;

        if (param.type === 'float' || param.type === 'number') {
          return (
            <ParameterSlider
              key={param.name}
              parameter={param}
              value={value}
              onChange={(val) => setParameter(param.name, val)}
            />
          );
        }

        if (param.type === 'boolean') {
          return (
            <div key={param.name} className="flex items-center justify-between p-4 bg-gray-700/50 rounded-lg">
              <div>
                <label className="font-medium text-white">{param.name}</label>
                <p className="text-sm text-gray-400 mt-1">{param.description}</p>
              </div>
              <label className="relative inline-flex items-center cursor-pointer">
                <input
                  type="checkbox"
                  checked={value}
                  onChange={(e) => setParameter(param.name, e.target.checked)}
                  className="sr-only peer"
                />
                <div className="w-11 h-6 bg-gray-600 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-gradient-to-r peer-checked:from-blue-600 peer-checked:to-purple-600"></div>
              </label>
            </div>
          );
        }

        return (
          <ParameterInput
            key={param.name}
            parameter={param}
            value={value}
            onChange={(val) => setParameter(param.name, val)}
          />
        );
      })}

      <div className="pt-4 border-t border-gray-700">
        <button
          onClick={resetParameters}
          className="w-full bg-gray-700 text-white px-4 py-3 rounded-lg hover:bg-gray-600 transition-colors font-medium"
        >
          🔄 Reset to Defaults
        </button>
      </div>
    </div>
  );
}