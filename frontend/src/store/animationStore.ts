import { create } from 'zustand';
import { Scene, AnimationStatus } from '@/lib/api';

interface AnimationState {
  // Current scene
  selectedScene: Scene | null;
  setSelectedScene: (scene: Scene | null) => void;
  
  // Animation parameters
  parameters: Record<string, any>;
  setParameter: (key: string, value: any) => void;
  setParameters: (params: Record<string, any>) => void;
  resetParameters: () => void;
  
  // Current animation
  currentAnimation: AnimationStatus | null;
  setCurrentAnimation: (animation: AnimationStatus | null) => void;
  
  // Video player state
  isPlaying: boolean;
  currentTime: number;
  duration: number;
  setIsPlaying: (playing: boolean) => void;
  setCurrentTime: (time: number) => void;
  setDuration: (duration: number) => void;
  
  // UI state
  isRendering: boolean;
  setIsRendering: (rendering: boolean) => void;
  
  // Quality settings
  quality: 'low_quality' | 'medium_quality' | 'high_quality';
  setQuality: (quality: 'low_quality' | 'medium_quality' | 'high_quality') => void;
}

export const useAnimationStore = create<AnimationState>((set, get) => ({
  // Current scene
  selectedScene: null,
  setSelectedScene: (scene) => {
    set({ selectedScene: scene });
    if (scene) {
      // Initialize parameters with defaults
      const defaultParams: Record<string, any> = {};
      scene.parameters.forEach(param => {
        defaultParams[param.name] = param.default;
      });
      set({ parameters: defaultParams });
    }
  },
  
  // Animation parameters
  parameters: {},
  setParameter: (key, value) => {
    set(state => ({
      parameters: { ...state.parameters, [key]: value }
    }));
  },
  setParameters: (params) => set({ parameters: params }),
  resetParameters: () => {
    const scene = get().selectedScene;
    if (scene) {
      const defaultParams: Record<string, any> = {};
      scene.parameters.forEach(param => {
        defaultParams[param.name] = param.default;
      });
      set({ parameters: defaultParams });
    }
  },
  
  // Current animation
  currentAnimation: null,
  setCurrentAnimation: (animation) => set({ currentAnimation: animation }),
  
  // Video player state
  isPlaying: false,
  currentTime: 0,
  duration: 0,
  setIsPlaying: (playing) => set({ isPlaying: playing }),
  setCurrentTime: (time) => set({ currentTime: time }),
  setDuration: (duration) => set({ duration: duration }),
  
  // UI state
  isRendering: false,
  setIsRendering: (rendering) => set({ isRendering: rendering }),
  
  // Quality settings
  quality: 'medium_quality',
  setQuality: (quality) => set({ quality }),
}));