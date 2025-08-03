'use client';

import { Link } from '@/i18n/navigation';
import { useTranslations } from 'next-intl';

export default function Features() {
  const t = useTranslations();
  
  const features = [
    {
      title: t('features.statistics.title'),
      description: t('features.statistics.description'),
      icon: '📊',
      examples: ["Distributions", "Hypothesis Testing", "Regression Analysis", "Bayesian Inference"],
      link: '/statistics'
    },
    {
      title: t('features.calculus.title'),
      description: t('features.calculus.description'),
      icon: '∫',
      examples: ["Limits & Continuity", "Differentiation", "Integration", "Series"],
      link: '/calculus'
    },
    {
      title: t('features.fourier.title'),
      description: t('features.fourier.description'),
      icon: '∿',
      examples: ["Fourier Series", "FFT Visualization", "Epicycles", "Wave Synthesis"],
      link: '/fourier'
    },
    {
      title: t('features.physics.title'),
      description: t('features.physics.description'),
      icon: '⚛',
      examples: ["Classical Mechanics", "Electromagnetism", "Quantum Mechanics", "Thermodynamics"]
    },
    {
      title: t('features.chemistry.title'),
      description: t('features.chemistry.description'),
      icon: '⚗',
      examples: ["Molecular Structure", "Chemical Reactions", "Atomic Orbitals", "Chemical Bonding"]
    },
  ];

  return (
    <div id="features" className="py-24 bg-gray-900/50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-white mb-4">
            {t('features.title')}
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            {t('features.description')}
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => {
            const content = (
              <>
                <div className="text-5xl mb-4">{feature.icon}</div>
                <h3 className="text-2xl font-semibold text-white mb-3">{feature.title}</h3>
                <p className="text-gray-400 mb-6">{feature.description}</p>
                <div className="space-y-2">
                  {feature.examples.map((example, i) => (
                    <div key={i} className="flex items-center text-gray-300">
                      <span className="text-green-400 mr-2">✓</span>
                      {example}
                    </div>
                  ))}
                </div>
                {feature.link && (
                  <div className="mt-6">
                    <span className="text-blue-400 font-semibold">{t('common.explore')} →</span>
                  </div>
                )}
              </>
            );

            return feature.link ? (
              <Link
                key={index}
                href={feature.link as any}
                className="bg-gray-800/50 backdrop-blur-sm rounded-xl p-8 hover:bg-gray-800/70 transition-all duration-300 hover:transform hover:-translate-y-2 block"
              >
                {content}
              </Link>
            ) : (
              <div
                key={index}
                className="bg-gray-800/50 backdrop-blur-sm rounded-xl p-8 hover:bg-gray-800/70 transition-all duration-300 hover:transform hover:-translate-y-2"
              >
                {content}
              </div>
            );
          })}
        </div>

        {/* New Statistics Feature Highlight */}
        <div className="mt-16 bg-gradient-to-r from-purple-900/50 to-blue-900/50 rounded-xl p-8 backdrop-blur-sm border border-purple-700/50">
          <div className="text-center">
            <div className="inline-flex items-center justify-center space-x-2 bg-purple-800/50 rounded-full px-4 py-1 mb-4">
              <span className="text-yellow-400">⭐</span>
              <span className="text-purple-200 text-sm font-semibold">NEW</span>
            </div>
            <h3 className="text-3xl font-bold text-white mb-4">
              {t('features.newStatistics.title')}
            </h3>
            <p className="text-xl text-gray-300 mb-6 max-w-3xl mx-auto">
              {t('features.newStatistics.description')}
            </p>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-8 mb-8">
              <div className="bg-gray-800/50 rounded-lg p-4">
                <div className="text-2xl mb-2">📈</div>
                <div className="text-sm text-gray-300">{t('features.newStatistics.features.distributions')}</div>
              </div>
              <div className="bg-gray-800/50 rounded-lg p-4">
                <div className="text-2xl mb-2">🧪</div>
                <div className="text-sm text-gray-300">{t('features.newStatistics.features.hypothesisTesting')}</div>
              </div>
              <div className="bg-gray-800/50 rounded-lg p-4">
                <div className="text-2xl mb-2">🎯</div>
                <div className="text-sm text-gray-300">{t('features.newStatistics.features.regression')}</div>
              </div>
              <div className="bg-gray-800/50 rounded-lg p-4">
                <div className="text-2xl mb-2">🎲</div>
                <div className="text-sm text-gray-300">{t('features.newStatistics.features.monteCarlo')}</div>
              </div>
            </div>
            <Link 
              href={"/statistics" as any}
              className="inline-flex items-center px-6 py-3 bg-purple-600 hover:bg-purple-700 text-white font-semibold rounded-lg transition-colors"
            >
              {t('features.newStatistics.exploreModule')}
              <span className="ml-2">→</span>
            </Link>
          </div>
        </div>

        <div className="mt-16 bg-gradient-to-r from-blue-900/50 to-purple-900/50 rounded-xl p-8 backdrop-blur-sm">
          <div className="text-center">
            <h3 className="text-2xl font-semibold text-white mb-4">
              {t('features.whyChoose.title')}
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
              <div>
                <div className="text-3xl mb-2">🎨</div>
                <h4 className="text-lg font-semibold text-white mb-2">{t('features.whyChoose.professional.title')}</h4>
                <p className="text-gray-300">{t('features.whyChoose.professional.description')}</p>
              </div>
              <div>
                <div className="text-3xl mb-2">⚡</div>
                <h4 className="text-lg font-semibold text-white mb-2">{t('features.whyChoose.realtime.title')}</h4>
                <p className="text-gray-300">{t('features.whyChoose.realtime.description')}</p>
              </div>
              <div>
                <div className="text-3xl mb-2">📚</div>
                <h4 className="text-lg font-semibold text-white mb-2">{t('features.whyChoose.educational.title')}</h4>
                <p className="text-gray-300">{t('features.whyChoose.educational.description')}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}