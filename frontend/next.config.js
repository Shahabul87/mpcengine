/** @type {import('next').NextConfig} */
const withNextIntl = require('next-intl/plugin')('./src/i18n/request.ts');

const nextConfig = {
  reactStrictMode: true,
  experimental: {
    // Enable better hydration debugging and optimize framer-motion
    optimizePackageImports: ['framer-motion'],
  },
  async rewrites() {
    return [
      {
        source: '/api/:path*',
        destination: 'http://localhost:8000/api/:path*',
      },
    ]
  },
  images: {
    domains: ['localhost'],
  },
  webpack: (config, { isServer }) => {
    // Improve chunk loading stability
    if (!isServer) {
      config.optimization.splitChunks = {
        ...config.optimization.splitChunks,
        cacheGroups: {
          ...config.optimization.splitChunks.cacheGroups,
          vendor: {
            test: /[\\/]node_modules[\\/]/,
            name: 'vendors',
            priority: 10,
            chunks: 'all',
          },
        },
      };
    }
    
    return config;
  },
  // Add turbopack config for better stability in Next.js 15
  turbopack: {
    rules: {},
  },
}

module.exports = withNextIntl(nextConfig);