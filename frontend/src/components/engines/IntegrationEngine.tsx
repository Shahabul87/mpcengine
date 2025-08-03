'use client';

import { useState } from 'react';
import { useQuery, useMutation } from '@tanstack/react-query';
import { animationsApi } from '@/lib/api';
import VideoPlayer from '@/components/VideoPlayer';
import EquationInput from '@/components/EquationInput';

type IntegrationType = 'riemann' | 'definite' | 'techniques';

export default function IntegrationEngine() {
  const [integrationType, setIntegrationType] = useState<IntegrationType>('riemann');
  const [parameters, setParameters] = useState({
    func_str: 'x**2',
    x_min: -2,
    x_max: 2,
    num_rectangles: 10,
    riemann_type: 'midpoint',
    show_area_value: true,
    antiderivative_str: 'x**3/3',
    show_ftc: true,
    technique: 'substitution',
    u_substitution: 'x**2 + 1',
  });
  const [currentVideo, setCurrentVideo] = useState<string | null>(null);

  const renderMutation = useMutation({
    mutationFn: animationsApi.create,
    onSuccess: async (data) => {
      // Poll for completion
      const pollStatus = async () => {
        const status = await animationsApi.getStatus(data.id);
        if (status.status === 'completed') {
          setCurrentVideo(`http://localhost:8000${status.video_url}`);
        } else if (status.status === 'pending' || status.status === 'rendering') {
          setTimeout(pollStatus, 1000);
        }
      };
      pollStatus();
    },
  });

  const handleRender = () => {
    let sceneId = '';
    let sceneParams = {};

    switch (integrationType) {
      case 'riemann':
        sceneId = 'integration_riemann';
        sceneParams = {
          func_str: parameters.func_str,
          x_min: parameters.x_min,
          x_max: parameters.x_max,
          num_rectangles: parameters.num_rectangles,
          riemann_type: parameters.riemann_type,
          show_area_value: parameters.show_area_value,
        };
        break;
      case 'definite':
        sceneId = 'integration_definite';
        sceneParams = {
          func_str: parameters.func_str,
          x_min: parameters.x_min,
          x_max: parameters.x_max,
          show_ftc: parameters.show_ftc,
          antiderivative_str: parameters.antiderivative_str,
        };
        break;
      case 'techniques':
        sceneId = 'integration_techniques';
        sceneParams = {
          technique: parameters.technique,
          func_str: parameters.func_str,
          u_substitution: parameters.u_substitution,
        };
        break;
    }

    renderMutation.mutate({
      scene_id: sceneId,
      parameters: sceneParams,
      quality: 'medium_quality',
      preview: false,
    });
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <h1 className="text-4xl font-bold text-white mb-8">Integration Engine</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Controls */}
        <div className="lg:col-span-1 space-y-6">
          {/* Integration Type Selector */}
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Integration Type</h3>
            <div className="space-y-2">
              <button
                onClick={() => setIntegrationType('riemann')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  integrationType === 'riemann'
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Riemann Sums</div>
                <div className="text-sm opacity-80">Numerical integration with rectangles</div>
              </button>
              <button
                onClick={() => setIntegrationType('definite')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  integrationType === 'definite'
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Definite Integrals</div>
                <div className="text-sm opacity-80">Area under curves & FTC</div>
              </button>
              <button
                onClick={() => setIntegrationType('techniques')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  integrationType === 'techniques'
                    ? 'bg-blue-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Integration Techniques</div>
                <div className="text-sm opacity-80">Substitution, parts, etc.</div>
              </button>
            </div>
          </div>

          {/* Parameters */}
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Parameters</h3>
            <div className="space-y-4">
              <EquationInput
                label="Function"
                value={parameters.func_str}
                onChange={(value) => setParameters({ ...parameters, func_str: value })}
                placeholder="e.g., x**2, sin(x), 1/(1+x**2)"
              />

              {integrationType !== 'techniques' && (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Lower Bound
                    </label>
                    <input
                      type="number"
                      value={parameters.x_min}
                      onChange={(e) => setParameters({ ...parameters, x_min: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
                      step="0.5"
                    />
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Upper Bound
                    </label>
                    <input
                      type="number"
                      value={parameters.x_max}
                      onChange={(e) => setParameters({ ...parameters, x_max: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
                      step="0.5"
                    />
                  </div>
                </>
              )}

              {integrationType === 'riemann' && (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Number of Rectangles
                    </label>
                    <input
                      type="range"
                      min="5"
                      max="50"
                      value={parameters.num_rectangles}
                      onChange={(e) => setParameters({ ...parameters, num_rectangles: parseInt(e.target.value) })}
                      className="w-full"
                    />
                    <div className="text-sm text-gray-400 mt-1">{parameters.num_rectangles} rectangles</div>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Riemann Type
                    </label>
                    <select
                      value={parameters.riemann_type}
                      onChange={(e) => setParameters({ ...parameters, riemann_type: e.target.value })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
                    >
                      <option value="left">Left Riemann Sum</option>
                      <option value="right">Right Riemann Sum</option>
                      <option value="midpoint">Midpoint Riemann Sum</option>
                    </select>
                  </div>
                </>
              )}

              {integrationType === 'definite' && (
                <EquationInput
                  label="Antiderivative (optional)"
                  value={parameters.antiderivative_str}
                  onChange={(value) => setParameters({ ...parameters, antiderivative_str: value })}
                  placeholder="e.g., x**3/3"
                />
              )}

              {integrationType === 'techniques' && (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Technique
                    </label>
                    <select
                      value={parameters.technique}
                      onChange={(e) => setParameters({ ...parameters, technique: e.target.value })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-blue-500"
                    >
                      <option value="substitution">U-Substitution</option>
                      <option value="parts">Integration by Parts</option>
                      <option value="partial_fractions">Partial Fractions</option>
                    </select>
                  </div>

                  {parameters.technique === 'substitution' && (
                    <EquationInput
                      label="U-Substitution"
                      value={parameters.u_substitution}
                      onChange={(value) => setParameters({ ...parameters, u_substitution: value })}
                      placeholder="e.g., x**2 + 1"
                    />
                  )}
                </>
              )}
            </div>

            <button
              onClick={handleRender}
              disabled={renderMutation.isPending}
              className="w-full mt-6 bg-gradient-to-r from-blue-600 to-blue-700 text-white py-3 rounded-lg hover:from-blue-700 hover:to-blue-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 font-medium"
            >
              {renderMutation.isPending ? 'Rendering...' : 'Render Animation'}
            </button>
          </div>
        </div>

        {/* Video Display */}
        <div className="lg:col-span-2">
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Visualization</h3>
            <div className="aspect-video bg-gray-900 rounded-lg overflow-hidden">
              {currentVideo ? (
                <VideoPlayer src={currentVideo} />
              ) : (
                <div className="flex items-center justify-center h-full">
                  <div className="text-center">
                    <div className="text-6xl mb-4">∫</div>
                    <p className="text-gray-400">Configure parameters and click render to visualize</p>
                  </div>
                </div>
              )}
            </div>

            {/* Common Integrals Reference */}
            <div className="mt-6 p-4 bg-gray-700/50 rounded-lg">
              <h4 className="text-sm font-semibold text-gray-300 mb-2">Common Functions to Try:</h4>
              <div className="grid grid-cols-2 gap-2 text-sm text-gray-400">
                <div>• x**2 → Area under parabola</div>
                <div>• sin(x) → Trigonometric integral</div>
                <div>• 1/x → Natural logarithm</div>
                <div>• exp(x) → Exponential growth</div>
                <div>• sqrt(x) → Root function</div>
                <div>• 1/(1+x**2) → Arctangent</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}