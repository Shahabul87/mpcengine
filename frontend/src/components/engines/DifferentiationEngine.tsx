'use client';

import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { animationsApi } from '@/lib/api';
import VideoPlayer from '@/components/VideoPlayer';
import EquationInput from '@/components/EquationInput';

type DifferentiationType = 'basic' | 'chain' | 'product' | 'implicit';

export default function DifferentiationEngine() {
  const [differentiationType, setDifferentiationType] = useState<DifferentiationType>('basic');
  const [parameters, setParameters] = useState({
    func_str: 'x**3 - 3*x',
    x_point: 1,
    show_tangent: true,
    show_secant_approach: true,
    animate_derivative_graph: true,
    outer_func: 'x**2',
    inner_func: 'sin(x)',
    func1: 'x**2',
    func2: 'sin(x)',
    equation: 'x**2 + y**2 = 25',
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

    switch (differentiationType) {
      case 'basic':
        sceneId = 'differentiation_basic';
        sceneParams = {
          func_str: parameters.func_str,
          x_point: parameters.x_point,
          show_tangent: parameters.show_tangent,
          show_secant_approach: parameters.show_secant_approach,
          animate_derivative_graph: parameters.animate_derivative_graph,
        };
        break;
      case 'chain':
        sceneId = 'chain_rule';
        sceneParams = {
          outer_func: parameters.outer_func,
          inner_func: parameters.inner_func,
        };
        break;
      case 'product':
        sceneId = 'product_rule';
        sceneParams = {
          func1: parameters.func1,
          func2: parameters.func2,
        };
        break;
      case 'implicit':
        sceneId = 'implicit_differentiation';
        sceneParams = {
          equation: parameters.equation,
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
      <h1 className="text-4xl font-bold text-white mb-8">Differentiation Engine</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Controls */}
        <div className="lg:col-span-1 space-y-6">
          {/* Differentiation Type Selector */}
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Differentiation Type</h3>
            <div className="space-y-2">
              <button
                onClick={() => setDifferentiationType('basic')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  differentiationType === 'basic'
                    ? 'bg-green-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Basic Differentiation</div>
                <div className="text-sm opacity-80">Derivatives & tangent lines</div>
              </button>
              <button
                onClick={() => setDifferentiationType('chain')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  differentiationType === 'chain'
                    ? 'bg-green-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Chain Rule</div>
                <div className="text-sm opacity-80">Composite functions</div>
              </button>
              <button
                onClick={() => setDifferentiationType('product')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  differentiationType === 'product'
                    ? 'bg-green-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Product Rule</div>
                <div className="text-sm opacity-80">Product of functions</div>
              </button>
              <button
                onClick={() => setDifferentiationType('implicit')}
                className={`w-full p-3 rounded-lg text-left transition-all ${
                  differentiationType === 'implicit'
                    ? 'bg-green-600 text-white'
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <div className="font-medium">Implicit Differentiation</div>
                <div className="text-sm opacity-80">Implicit equations</div>
              </button>
            </div>
          </div>

          {/* Parameters */}
          <div className="bg-gray-800 rounded-xl p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Parameters</h3>
            <div className="space-y-4">
              {differentiationType === 'basic' && (
                <>
                  <EquationInput
                    label="Function"
                    value={parameters.func_str}
                    onChange={(value) => setParameters({ ...parameters, func_str: value })}
                    placeholder="e.g., x**3 - 3*x"
                  />
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-1">
                      Point of Interest
                    </label>
                    <input
                      type="number"
                      value={parameters.x_point}
                      onChange={(e) => setParameters({ ...parameters, x_point: parseFloat(e.target.value) })}
                      className="w-full px-3 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white focus:outline-none focus:border-green-500"
                      step="0.1"
                    />
                  </div>
                  <div className="space-y-2">
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_tangent}
                        onChange={(e) => setParameters({ ...parameters, show_tangent: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show tangent line</span>
                    </label>
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.show_secant_approach}
                        onChange={(e) => setParameters({ ...parameters, show_secant_approach: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Animate secant approach</span>
                    </label>
                    <label className="flex items-center space-x-2">
                      <input
                        type="checkbox"
                        checked={parameters.animate_derivative_graph}
                        onChange={(e) => setParameters({ ...parameters, animate_derivative_graph: e.target.checked })}
                        className="form-checkbox"
                      />
                      <span className="text-sm text-gray-300">Show derivative graph</span>
                    </label>
                  </div>
                </>
              )}

              {differentiationType === 'chain' && (
                <>
                  <EquationInput
                    label="Outer Function f(u)"
                    value={parameters.outer_func}
                    onChange={(value) => setParameters({ ...parameters, outer_func: value })}
                    placeholder="e.g., u**2"
                  />
                  <EquationInput
                    label="Inner Function g(x)"
                    value={parameters.inner_func}
                    onChange={(value) => setParameters({ ...parameters, inner_func: value })}
                    placeholder="e.g., sin(x)"
                  />
                </>
              )}

              {differentiationType === 'product' && (
                <>
                  <EquationInput
                    label="First Function f(x)"
                    value={parameters.func1}
                    onChange={(value) => setParameters({ ...parameters, func1: value })}
                    placeholder="e.g., x**2"
                  />
                  <EquationInput
                    label="Second Function g(x)"
                    value={parameters.func2}
                    onChange={(value) => setParameters({ ...parameters, func2: value })}
                    placeholder="e.g., sin(x)"
                  />
                </>
              )}

              {differentiationType === 'implicit' && (
                <EquationInput
                  label="Implicit Equation"
                  value={parameters.equation}
                  onChange={(value) => setParameters({ ...parameters, equation: value })}
                  placeholder="e.g., x**2 + y**2 = 25"
                />
              )}
            </div>

            <button
              onClick={handleRender}
              disabled={renderMutation.isPending}
              className="w-full mt-6 bg-gradient-to-r from-green-600 to-green-700 text-white py-3 rounded-lg hover:from-green-700 hover:to-green-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 font-medium"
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
                    <div className="text-6xl mb-4">dℱ/dx</div>
                    <p className="text-gray-400">Configure parameters and click render to visualize</p>
                  </div>
                </div>
              )}
            </div>

            {/* Differentiation Rules Reference */}
            <div className="mt-6 p-4 bg-gray-700/50 rounded-lg">
              <h4 className="text-sm font-semibold text-gray-300 mb-2">Differentiation Rules:</h4>
              <div className="grid grid-cols-2 gap-2 text-sm text-gray-400">
                <div>• Power: d/dx[xⁿ] = nxⁿ⁻¹</div>
                <div>• Chain: d/dx[f(g(x))] = f′(g(x))·g′(x)</div>
                <div>• Product: d/dx[f·g] = f′g + fg′</div>
                <div>• Quotient: d/dx[f/g] = (f′g - fg′)/g²</div>
                <div>• Trig: d/dx[sin(x)] = cos(x)</div>
                <div>• Exp: d/dx[eˣ] = eˣ</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}