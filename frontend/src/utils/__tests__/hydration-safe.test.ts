/**
 * Tests for hydration-safe utilities
 */

import {
  createSeededRandom,
  createStableIdGenerator,
  createDeterministicParticles,
  createDeterministicColors,
  SafeTiming,
  HydrationValidation,
  HydrationSafe,
} from '../hydration-safe';

describe('Hydration-Safe Utilities', () => {
  describe('createSeededRandom', () => {
    it('should generate consistent random values with same seed', () => {
      const random1 = createSeededRandom(12345);
      const random2 = createSeededRandom(12345);
      
      const values1 = Array.from({ length: 10 }, () => random1());
      const values2 = Array.from({ length: 10 }, () => random2());
      
      expect(values1).toEqual(values2);
    });

    it('should generate different values with different seeds', () => {
      const random1 = createSeededRandom(12345);
      const random2 = createSeededRandom(54321);
      
      const values1 = Array.from({ length: 10 }, () => random1());
      const values2 = Array.from({ length: 10 }, () => random2());
      
      expect(values1).not.toEqual(values2);
    });

    it('should generate values between 0 and 1', () => {
      const random = createSeededRandom();
      const values = Array.from({ length: 100 }, () => random());
      
      values.forEach(value => {
        expect(value).toBeGreaterThanOrEqual(0);
        expect(value).toBeLessThan(1);
      });
    });
  });

  describe('createStableIdGenerator', () => {
    it('should generate incremental IDs', () => {
      const generateId = createStableIdGenerator('test');
      
      expect(generateId()).toBe('test_1');
      expect(generateId()).toBe('test_2');
      expect(generateId()).toBe('test_3');
    });

    it('should use custom prefix and start value', () => {
      const generateId = createStableIdGenerator('custom', 100);
      
      expect(generateId()).toBe('custom_100');
      expect(generateId()).toBe('custom_101');
    });
  });

  describe('createDeterministicParticles', () => {
    it('should generate consistent particles with same parameters', () => {
      const bounds = { width: 800, height: 600 };
      const particles1 = createDeterministicParticles(5, bounds, 12345);
      const particles2 = createDeterministicParticles(5, bounds, 12345);
      
      expect(particles1).toEqual(particles2);
    });

    it('should generate particles within bounds', () => {
      const bounds = { width: 800, height: 600 };
      const particles = createDeterministicParticles(10, bounds);
      
      particles.forEach(particle => {
        expect(particle.initialX).toBeGreaterThanOrEqual(0);
        expect(particle.initialX).toBeLessThanOrEqual(bounds.width);
        expect(particle.initialY).toBeGreaterThanOrEqual(0);
        expect(particle.initialY).toBeLessThanOrEqual(bounds.height);
      });
    });

    it('should generate correct number of particles', () => {
      const bounds = { width: 800, height: 600 };
      const particles = createDeterministicParticles(7, bounds);
      
      expect(particles).toHaveLength(7);
    });
  });

  describe('createDeterministicColors', () => {
    it('should generate consistent colors with same parameters', () => {
      const colors1 = createDeterministicColors(5, 12345);
      const colors2 = createDeterministicColors(5, 12345);
      
      expect(colors1).toEqual(colors2);
    });

    it('should generate valid HSL colors', () => {
      const colors = createDeterministicColors(10);
      
      colors.forEach(color => {
        expect(color).toMatch(/^hsl\(\d+, \d+%, \d+%\)$/);
      });
    });
  });

  describe('SafeTiming', () => {
    it('should return stable time for getStableTime', () => {
      const time1 = SafeTiming.getStableTime();
      const time2 = SafeTiming.getStableTime();
      
      expect(time1).toBe(0);
      expect(time2).toBe(0);
      expect(time1).toBe(time2);
    });

    it('should throw error for getCurrentTime in SSR environment', () => {
      // Mock SSR environment
      const originalWindow = global.window;
      delete (global as any).window;
      
      expect(() => SafeTiming.getCurrentTime()).toThrow(
        'getCurrentTime() can only be used on the client side'
      );
      
      // Restore window
      global.window = originalWindow;
    });
  });

  describe('HydrationValidation', () => {
    it('should identify likely timestamps as non-deterministic', () => {
      const consoleSpy = jest.spyOn(console, 'warn').mockImplementation();
      
      HydrationValidation.validateDeterministic(Date.now(), 'timestamp');
      
      expect(consoleSpy).toHaveBeenCalledWith(
        expect.stringContaining('HYDRATION RISK')
      );
      
      consoleSpy.mockRestore();
    });

    it('should identify Math.random() values as non-deterministic', () => {
      const consoleSpy = jest.spyOn(console, 'warn').mockImplementation();
      
      HydrationValidation.validateDeterministic(Math.random(), 'randomValue');
      
      expect(consoleSpy).toHaveBeenCalledWith(
        expect.stringContaining('HYDRATION RISK')
      );
      
      consoleSpy.mockRestore();
    });

    it('should not warn for deterministic values', () => {
      const consoleSpy = jest.spyOn(console, 'warn').mockImplementation();
      
      HydrationValidation.validateDeterministic(42, 'stableValue');
      HydrationValidation.validateDeterministic('hello', 'stableString');
      
      expect(consoleSpy).not.toHaveBeenCalled();
      
      consoleSpy.mockRestore();
    });
  });

  describe('HydrationSafe', () => {
    it('should correctly identify deterministic values', () => {
      expect(HydrationSafe.isDeterministic(42)).toBe(true);
      expect(HydrationSafe.isDeterministic('hello')).toBe(true);
      expect(HydrationSafe.isDeterministic(Date.now())).toBe(false);
      expect(HydrationSafe.isDeterministic(Math.random())).toBe(false);
    });

    it('should correctly identify browser environment', () => {
      expect(HydrationSafe.isBrowser()).toBe(true); // In Jest, window is available
    });

    it('should safely access browser APIs', () => {
      const result = HydrationSafe.getBrowserAPI(
        () => window.innerWidth,
        800
      );
      
      expect(typeof result).toBe('number');
    });

    it('should return fallback in SSR environment', () => {
      // Mock SSR environment
      const originalWindow = global.window;
      delete (global as any).window;
      
      const result = HydrationSafe.getBrowserAPI(
        () => (window as any).innerWidth,
        800
      );
      
      expect(result).toBe(800);
      
      // Restore window
      global.window = originalWindow;
    });
  });
});

describe('Integration Tests', () => {
  it('should prevent hydration mismatches in particle generation', () => {
    // Simulate server render
    const serverParticles = createDeterministicParticles(5, { width: 800, height: 600 }, 12345);
    
    // Simulate client render with same parameters
    const clientParticles = createDeterministicParticles(5, { width: 800, height: 600 }, 12345);
    
    // Should be identical to prevent hydration mismatch
    expect(serverParticles).toEqual(clientParticles);
  });

  it('should generate consistent animation data for SSR', () => {
    const seededRandom = createSeededRandom(42);
    const generateId = createStableIdGenerator('anim');
    
    // Simulate complex animation data generation
    const animationData = Array.from({ length: 3 }, () => ({
      id: generateId(),
      x: seededRandom() * 100,
      y: seededRandom() * 100,
      rotation: seededRandom() * 360,
      scale: seededRandom() * 2 + 0.5,
    }));
    
    // Generate same data again
    const seededRandom2 = createSeededRandom(42);
    const generateId2 = createStableIdGenerator('anim');
    
    const animationData2 = Array.from({ length: 3 }, () => ({
      id: generateId2(),
      x: seededRandom2() * 100,
      y: seededRandom2() * 100,
      rotation: seededRandom2() * 360,
      scale: seededRandom2() * 2 + 0.5,
    }));
    
    expect(animationData).toEqual(animationData2);
  });
});