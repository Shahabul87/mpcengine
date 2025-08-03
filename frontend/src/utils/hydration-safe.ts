/**
 * Hydration-Safe Utilities
 * 
 * This module provides utilities to prevent hydration mismatches in Next.js applications.
 * Use these utilities instead of direct Math.random(), Date.now(), etc. in components.
 */

/**
 * Creates a seeded random number generator for deterministic values
 * Use this instead of Math.random() in components that need consistent server/client rendering
 */
export function createSeededRandom(seed: number = 12345) {
  let randomSeed = seed;
  
  return () => {
    randomSeed = (randomSeed * 9301 + 49297) % 233280;
    return randomSeed / 233280;
  };
}

/**
 * Generates a stable ID counter for components
 * Use this instead of Date.now() or Math.random() for generating IDs
 */
export function createStableIdGenerator(prefix: string = 'id', startFrom: number = 1) {
  let counter = startFrom;
  
  return () => `${prefix}_${counter++}`;
}

/**
 * Creates deterministic particle data for animations
 * Use this for particle systems that need consistent initial states
 */
export function createDeterministicParticles(
  count: number,
  bounds: { width: number; height: number },
  seed: number = 12345
) {
  const seededRandom = createSeededRandom(seed);
  
  return Array.from({ length: count }, (_, i) => ({
    id: i,
    initialX: seededRandom() * bounds.width,
    initialY: seededRandom() * bounds.height,
    animateX: seededRandom() * bounds.width,
    animateY: seededRandom() * bounds.height,
    duration: seededRandom() * 10 + 10,
    delay: seededRandom() * 2,
  }));
}

/**
 * Safe color generator using seeded random
 * Generates consistent colors for animations
 */
export function createDeterministicColors(count: number, seed: number = 12345) {
  const seededRandom = createSeededRandom(seed);
  
  return Array.from({ length: count }, (_, i) => {
    const hue = Math.floor(seededRandom() * 360);
    const saturation = Math.floor(seededRandom() * 30) + 70; // 70-100%
    const lightness = Math.floor(seededRandom() * 20) + 50; // 50-70%
    
    return `hsl(${hue}, ${saturation}%, ${lightness}%)`;
  });
}

/**
 * Safe timing utilities for animations
 * Use these instead of Date.now() or performance.now() in initial render
 */
export const SafeTiming = {
  /**
   * Returns a stable time value for initial render
   * Only use this for deterministic initial states
   */
  getStableTime: () => 0,
  
  /**
   * Returns current time - ONLY use in useEffect or after component mount
   */
  getCurrentTime: () => {
    if (typeof window === 'undefined') {
      throw new Error('getCurrentTime() can only be used on the client side. Use getStableTime() for initial render.');
    }
    return Date.now();
  },
  
  /**
   * Safe performance timing - ONLY use in useEffect or after component mount
   */
  getPerformanceTime: () => {
    if (typeof window === 'undefined' || !window.performance) {
      throw new Error('getPerformanceTime() can only be used on the client side with performance API.');
    }
    return performance.now();
  }
};

/**
 * Hook to safely check if component has mounted
 * Use this to conditionally render browser-specific content
 */
import { useState, useEffect } from 'react';

export function useHasMounted() {
  const [hasMounted, setHasMounted] = useState(false);
  
  useEffect(() => {
    setHasMounted(true);
  }, []);
  
  return hasMounted;
}

/**
 * Hook to safely get window dimensions
 * Returns 0x0 during SSR, real dimensions after hydration
 */
export function useSafeWindowSize() {
  const [windowSize, setWindowSize] = useState({ width: 0, height: 0 });
  const hasMounted = useHasMounted();
  
  useEffect(() => {
    if (hasMounted && typeof window !== 'undefined') {
      const updateSize = () => {
        setWindowSize({
          width: window.innerWidth,
          height: window.innerHeight,
        });
      };
      
      updateSize();
      window.addEventListener('resize', updateSize);
      
      return () => window.removeEventListener('resize', updateSize);
    }
  }, [hasMounted]);
  
  return windowSize;
}

/**
 * Validation functions to catch hydration issues early
 */
export const HydrationValidation = {
  /**
   * Warns if non-deterministic values are used during render
   */
  validateDeterministic: (value: any, valueName: string) => {
    if (process.env.NODE_ENV === 'development') {
      const problematicPatterns = [
        () => typeof value === 'number' && value > 1000000000000, // Likely timestamp
        () => typeof value === 'string' && /^[0-9]{13}/.test(value), // Timestamp string
        () => typeof value === 'number' && value > 0 && value < 1 && value.toString().length > 10, // Likely Math.random()
      ];
      
      const isProblematic = problematicPatterns.some(check => check());
      
      if (isProblematic) {
        console.warn(
          `⚠️ HYDRATION RISK: ${valueName} appears to be non-deterministic (${value}). ` +
          `This may cause hydration mismatches. Consider using hydration-safe utilities.`
        );
      }
    }
  },
  
  /**
   * Checks if browser APIs are being used during SSR
   */
  validateBrowserAPI: (apiName: string) => {
    if (typeof window === 'undefined') {
      throw new Error(
        `❌ HYDRATION ERROR: ${apiName} cannot be used during server-side rendering. ` +
        `Wrap with ClientOnly component or check if mounted first.`
      );
    }
  }
};

/**
 * Type guards for hydration safety
 */
export const HydrationSafe = {
  /**
   * Type guard to ensure a value is deterministic
   */
  isDeterministic: (value: any): boolean => {
    if (typeof value === 'number') {
      // Check if it's likely a timestamp or Math.random()
      return !(value > 1000000000000 || (value > 0 && value < 1 && value.toString().length > 10));
    }
    
    if (typeof value === 'string') {
      // Check if it contains timestamp patterns
      return !/^[0-9]{13}/.test(value);
    }
    
    return true;
  },
  
  /**
   * Ensures browser APIs are available
   */
  isBrowser: (): boolean => typeof window !== 'undefined',
  
  /**
   * Safe way to access browser APIs
   */
  getBrowserAPI: <T>(getter: () => T, fallback: T): T => {
    return typeof window !== 'undefined' ? getter() : fallback;
  }
};

/**
 * Development helpers
 */
export const HydrationDebug = {
  /**
   * Logs component render info to help debug hydration issues
   */
  logRender: (componentName: string, props?: any) => {
    if (process.env.NODE_ENV === 'development') {
      const renderSide = typeof window === 'undefined' ? 'SERVER' : 'CLIENT';
      console.log(`🔍 ${componentName} rendered on ${renderSide}`, props);
    }
  },
  
  /**
   * Warns about potential hydration issues in development
   */
  warnIfHydrationRisk: (componentName: string, risks: string[]) => {
    if (process.env.NODE_ENV === 'development' && risks.length > 0) {
      console.warn(
        `⚠️ ${componentName} has potential hydration risks:`,
        risks.map(risk => `\n  - ${risk}`).join('')
      );
    }
  }
};

// Re-export commonly used utilities
export { useHasMounted as useIsMounted };
export { createSeededRandom as seededRandom };
export { createStableIdGenerator as stableId };