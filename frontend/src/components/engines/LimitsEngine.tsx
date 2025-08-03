'use client';

import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { animationsApi } from '@/lib/api';
import VideoPlayer from '@/components/VideoPlayer';
import EquationInput from '@/components/EquationInput';

type LimitType = 'limit' | 'continuity' | 'epsilon_delta';

export default function LimitsEngine() {
  const [limitType, setLimitType] = useState<LimitType>('limit');
  const [parameters, setParameters] = useState({
    func_str: '(x**2 - 1)/(x - 1)',
    limit_point: 1,
    approach_from: 'both',
    epsilon: 0.1,
    delta: 0.05,
    show_epsilon_band: true,
    show_delta_band: true,
    show_limit_process: true,
    show_table: true,
    check_point: 0,
    show_removable: true,
    show_jump: true,
    show_infinite: true,
  });
  const [currentVideo, setCurrentVideo] = useState<string | null>(null);

  const renderMutation = useMutation({
    mutationFn: animationsApi.create,
    onSuccess: async (data) => {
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

    switch (limitType) {
      case 'limit':
        sceneId = 'limit_visualization';
        sceneParams = {
          func_str: parameters.func_str,
          limit_point: parameters.limit_point,
          approach_from: parameters.approach_from,
          show_limit_process: parameters.show_limit_process,
          show_table: parameters.show_table,
        };
        break;
      case 'continuity':
        sceneId = 'continuity_visualization';
        sceneParams = {
          func_str: parameters.func_str,
          check_point: parameters.check_point,
          show_removable: parameters.show_removable,
          show_jump: parameters.show_jump,
          show_infinite: parameters.show_infinite,
        };
        break;
      case 'epsilon_delta':
        sceneId = 'epsilon_delta_proof';
        sceneParams = {
          func_str: parameters.func_str,
          limit_point: parameters.limit_point,
          epsilon: parameters.epsilon,
          delta: parameters.delta,
          show_epsilon_band: parameters.show_epsilon_band,
          show_delta_band: parameters.show_delta_band,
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
      <h1 className="text-4xl font-bold text-white mb-8">Limits & Continuity Engine</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Controls */}
        <div className="lg:col-span-1 space-y-6">
          {/* Limit Type Selector */}
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Visualization Type</h3>
            <div className="space-y-2">
              <button
                onClick={() => setLimitType('limit')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  limitType === 'limit'
                    ? 'bg-purple-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Limit Visualization</div>
                <div className="text-sm opacity-80">Approach & calculation</div>
              </button>
              <button
                onClick={() => setLimitType('continuity')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  limitType === 'continuity'
                    ? 'bg-purple-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Continuity Analysis</div>
                <div className="text-sm opacity-80">Discontinuity types</div>
              </button>
              <button
                onClick={() => setLimitType('epsilon_delta')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  limitType === 'epsilon_delta'
                    ? 'bg-purple-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Epsilon-Delta Proof</div>
                <div className="text-sm opacity-80">Formal definition</div>
              </button>
            </div>
          </div>

          {/* Parameters */}
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Parameters</h3>
            <div className="space-y-4">
              {(limitType === 'limit' || limitType === 'epsilon_delta') && (
                <>
                  <EquationInput
                    label="Function"
                    value={parameters.func_str}
                    onChange={(value) => setParameters({ ...parameters, func_str: value })}
                    placeholder="e.g., (x**2 - 1)/(x - 1)"
                  />
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Limit Point
                    </label>
                    <input
                      type="number"
                      value={parameters.limit_point}
                      onChange={(e) => setParameters({ ...parameters, limit_point: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-purple-500"
                      step="0.1"
                    />
                  </div>
                </>
              )}

              {limitType === 'limit' && (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Approach From
                    </label>
                    <select
                      value={parameters.approach_from}
                      onChange={(e) => setParameters({ ...parameters, approach_from: e.target.value })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-purple-500"
                    >
                      <option value="both">Both Sides</option>
                      <option value="left">Left Only</option>
                      <option value="right">Right Only</option>
                    </select>
                  </div>
                  <div className="space-y-2">
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_limit_process}
                        onChange={(e) => setParameters({ ...parameters, show_limit_process: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show limit process</span>
                    </label>
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_table}
                        onChange={(e) => setParameters({ ...parameters, show_table: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show value table</span>
                    </label>
                  </div>
                </>
              )}

              {limitType === 'continuity' && (
                <>
                  <EquationInput
                    label="Function"
                    value={parameters.func_str}
                    onChange={(value) => setParameters({ ...parameters, func_str: value })}
                    placeholder="e.g., 1/x"
                  />
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Check Point
                    </label>
                    <input
                      type="number"
                      value={parameters.check_point}
                      onChange={(e) => setParameters({ ...parameters, check_point: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-purple-500"
                      step="0.1"
                    />
                  </div>
                  <div className="space-y-2">
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_removable}
                        onChange={(e) => setParameters({ ...parameters, show_removable: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show removable discontinuities</span>
                    </label>
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_jump}
                        onChange={(e) => setParameters({ ...parameters, show_jump: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show jump discontinuities</span>
                    </label>
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_infinite}
                        onChange={(e) => setParameters({ ...parameters, show_infinite: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show infinite discontinuities</span>
                    </label>
                  </div>
                </>
              )}

              {limitType === 'epsilon_delta' && (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Epsilon (ε)
                    </label>
                    <input
                      type="number"
                      value={parameters.epsilon}
                      onChange={(e) => setParameters({ ...parameters, epsilon: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-purple-500"
                      step="0.01"
                      min="0.01"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Delta (δ)
                    </label>
                    <input
                      type="number"
                      value={parameters.delta}
                      onChange={(e) => setParameters({ ...parameters, delta: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-purple-500"
                      step="0.01"
                      min="0.01"
                    />
                  </div>
                  <div className="space-y-2">
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_epsilon_band}
                        onChange={(e) => setParameters({ ...parameters, show_epsilon_band: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show epsilon band</span>
                    </label>
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_delta_band}
                        onChange={(e) => setParameters({ ...parameters, show_delta_band: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show delta band</span>
                    </label>
                  </div>
                </>
              )}
            </div>

            <button
              onClick={handleRender}
              disabled={renderMutation.isPending}
              className="w-full mt-6 bg-gradient-to-r from-purple-600 to-purple-700 text-white py-3 rounded-lg hover:from-purple-700 hover:to-purple-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 font-medium"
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
                    <div className="text-6xl mb-4">lim</div>
                    <p className="text-gray-400">Configure parameters and click render to visualize</p>
                  </div>
                </div>
              )}
            </div>

            {/* Limits & Continuity Reference */}
            <div className="mt-6 p-4 bg-gray-700/50 rounded-lg">
              <h4 className="text-sm font-semibold text-gray-300 mb-2">Key Concepts:</h4>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-gray-400">
                <div>
                  <div className="font-medium text-gray-300 mb-1">Limit Properties:</div>
                  <div>• lim[f(x) + g(x)] = lim f(x) + lim g(x)</div>
                  <div>• lim[c·f(x)] = c·lim f(x)</div>
                  <div>• lim[f(x)·g(x)] = lim f(x)·lim g(x)</div>
                </div>
                <div>
                  <div className="font-medium text-gray-300 mb-1">Continuity at a point:</div>
                  <div>• f(a) is defined</div>
                  <div>• lim(x→a) f(x) exists</div>
                  <div>• lim(x→a) f(x) = f(a)</div>
                </div>
              </div>
              <div className="mt-3 text-sm text-gray-400">
                <div className="font-medium text-gray-300 mb-1">ε-δ Definition:</div>
                <div>For every ε &gt; 0, there exists δ &gt; 0 such that |x - a| &lt; δ implies |f(x) - L| &lt; ε</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}