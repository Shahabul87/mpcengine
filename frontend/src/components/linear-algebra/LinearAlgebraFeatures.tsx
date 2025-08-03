'use client';

import { motion } from 'framer-motion';
import { useTranslations } from 'next-intl';
import { Link } from '@/i18n/navigation';

export default function LinearAlgebraFeatures() {
  const t = useTranslations('linearAlgebra');

  const features = [
    {
      titleKey: 'matrixOperations',
      descriptionKey: 'matrixOperationsDesc',
      icon: '⊞',
      color: 'from-blue-500 to-purple-600',
      href: '/linear-algebra' as const
    },
    {
      titleKey: 'vectorSpaces',
      descriptionKey: 'vectorSpacesDesc',
      icon: '⃗',
      color: 'from-purple-500 to-pink-600',
      href: '/linear-algebra' as const
    },
    {
      titleKey: 'eigenvalues',
      descriptionKey: 'eigenvaluesDesc',
      icon: 'λ',
      color: 'from-pink-500 to-red-600',
      href: '/linear-algebra' as const
    },
    {
      titleKey: 'transformations',
      descriptionKey: 'transformationsDesc',
      icon: '↻',
      color: 'from-green-500 to-blue-600',
      href: '/linear-algebra' as const
    },
    {
      titleKey: 'systems',
      descriptionKey: 'systemsDesc',
      icon: '∑',
      color: 'from-yellow-500 to-orange-600',
      href: '/linear-algebra' as const
    },
    {
      titleKey: 'decomposition',
      descriptionKey: 'decompositionDesc',
      icon: '∇',
      color: 'from-indigo-500 to-purple-600',
      href: '/linear-algebra' as const
    }
  ];

  return (
    <section className="py-20 bg-gray-50">
      <div className="max-w-7xl mx-auto px-6">
        <motion.div
          className="text-center mb-16"
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            {t('features')}
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            {t('featuresDescription')}
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={feature.titleKey}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: index * 0.1 }}
              whileHover={{ y: -5 }}
              className="group"
            >
              <Link href={feature.href}>
                <div className="bg-white rounded-xl p-8 shadow-lg hover:shadow-xl transition-all duration-300 cursor-pointer border border-gray-100">
                  <div className={`w-16 h-16 bg-gradient-to-r ${feature.color} rounded-xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform duration-300`}>
                    <span className="text-3xl text-white font-bold">
                      {feature.icon}
                    </span>
                  </div>
                  
                  <h3 className="text-2xl font-bold text-gray-900 mb-4 group-hover:text-purple-600 transition-colors">
                    {t(feature.titleKey)}
                  </h3>
                  
                  <p className="text-gray-600 leading-relaxed">
                    {t(feature.descriptionKey)}
                  </p>

                  <motion.div
                    className="mt-6 flex items-center text-purple-600 font-semibold"
                    initial={{ x: 0 }}
                    whileHover={{ x: 5 }}
                  >
                    <span>{t('explore')}</span>
                    <svg className="ml-2 w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 8l4 4m0 0l-4 4m4-4H3" />
                    </svg>
                  </motion.div>
                </div>
              </Link>
            </motion.div>
          ))}
        </div>

        {/* Interactive Preview Section */}
        <motion.div
          className="mt-20 bg-white rounded-2xl p-8 shadow-lg"
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          <div className="text-center mb-8">
            <h3 className="text-3xl font-bold text-gray-900 mb-4">
              {t('interactivePreview')}
            </h3>
            <p className="text-gray-600">
              {t('previewDescription')}
            </p>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
            {/* Matrix Visualization */}
            <div className="flex justify-center">
              <motion.div
                className="bg-gradient-to-br from-purple-100 to-blue-100 p-8 rounded-xl"
                whileHover={{ scale: 1.02 }}
              >
                <div className="font-mono text-2xl text-purple-900">
                  <div className="flex items-center justify-center mb-4">
                    <span className="text-lg mr-2">A =</span>
                    <div className="border-l-2 border-r-2 border-purple-600 px-4 py-2">
                      <div className="grid grid-cols-2 gap-6">
                        <motion.span 
                          animate={{ color: ['#7c3aed', '#3b82f6', '#7c3aed'] }}
                          transition={{ duration: 2, repeat: Infinity }}
                        >
                          2
                        </motion.span>
                        <motion.span 
                          animate={{ color: ['#7c3aed', '#3b82f6', '#7c3aed'] }}
                          transition={{ duration: 2, repeat: Infinity, delay: 0.5 }}
                        >
                          1
                        </motion.span>
                        <motion.span 
                          animate={{ color: ['#7c3aed', '#3b82f6', '#7c3aed'] }}
                          transition={{ duration: 2, repeat: Infinity, delay: 1.0 }}
                        >
                          0
                        </motion.span>
                        <motion.span 
                          animate={{ color: ['#7c3aed', '#3b82f6', '#7c3aed'] }}
                          transition={{ duration: 2, repeat: Infinity, delay: 1.5 }}
                        >
                          3
                        </motion.span>
                      </div>
                    </div>
                  </div>
                </div>
              </motion.div>
            </div>

            {/* Features List */}
            <div className="space-y-4">
              {[
                'Real-time matrix manipulation',
                'Step-by-step solutions',
                'Interactive transformations',
                'Visual geometric interpretations'
              ].map((feature, index) => (
                <motion.div
                  key={index}
                  className="flex items-center space-x-3"
                  initial={{ opacity: 0, x: -20 }}
                  whileInView={{ opacity: 1, x: 0 }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                >
                  <div className="w-2 h-2 bg-purple-600 rounded-full"></div>
                  <span className="text-gray-700">{feature}</span>
                </motion.div>
              ))}
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}