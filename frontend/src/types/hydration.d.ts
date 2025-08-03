/**
 * Type definitions for hydration-safe utilities
 */

export interface SeededRandomFunction {
  (): number;
}

export interface StableIdGenerator {
  (): string;
}

export interface DeterministicParticle {
  id: number;
  initialX: number;
  initialY: number;
  animateX: number;
  animateY: number;
  duration: number;
  delay: number;
}

export interface ParticleBounds {
  width: number;
  height: number;
}

export interface WindowSize {
  width: number;
  height: number;
}

export interface HydrationSafeConfig {
  /** Enable validation warnings in development */
  enableValidation?: boolean;
  /** Default seed for random generation */
  defaultSeed?: number;
  /** Default ID prefix */
  defaultIdPrefix?: string;
}

/**
 * Types for components that may cause hydration mismatches
 */
export interface HydrationRiskyComponent {
  usesRandomValues?: boolean;
  usesBrowserAPIs?: boolean;
  usesCurrentTime?: boolean;
  hasNonDeterministicBehavior?: boolean;
}

/**
 * Props for ClientOnly wrapper components
 */
export interface ClientOnlyProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

/**
 * Props for NoSSR wrapper components
 */
export interface NoSSRProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

/**
 * Animation data that must be deterministic for SSR
 */
export interface DeterministicAnimationData {
  id: string | number;
  x: number;
  y: number;
  rotation?: number;
  scale?: number;
  opacity?: number;
  color?: string;
  duration?: number;
  delay?: number;
}

/**
 * Safe timing utilities interface
 */
export interface SafeTimingAPI {
  getStableTime(): number;
  getCurrentTime(): number;
  getPerformanceTime(): number;
}

/**
 * Validation utilities interface
 */
export interface HydrationValidationAPI {
  validateDeterministic(value: any, valueName: string): void;
  validateBrowserAPI(apiName: string): void;
}

/**
 * Type guards interface
 */
export interface HydrationSafeAPI {
  isDeterministic(value: any): boolean;
  isBrowser(): boolean;
  getBrowserAPI<T>(getter: () => T, fallback: T): T;
}

/**
 * Debug utilities interface
 */
export interface HydrationDebugAPI {
  logRender(componentName: string, props?: any): void;
  warnIfHydrationRisk(componentName: string, risks: string[]): void;
}

/**
 * Global hydration configuration
 */
declare global {
  namespace NodeJS {
    interface ProcessEnv {
      /** Enable hydration validation warnings */
      NEXT_PUBLIC_HYDRATION_DEBUG?: string;
      /** Default seed for deterministic values */
      NEXT_PUBLIC_HYDRATION_SEED?: string;
    }
  }
}

export {};