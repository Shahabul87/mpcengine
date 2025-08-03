// Import and re-export types from API
import type {
  Scene,
  SceneParameter,
  AnimationRequest,
  AnimationResponse,
  AnimationStatus,
} from '../lib/api';

export type {
  Scene,
  SceneParameter,
  AnimationRequest,
  AnimationResponse,
  AnimationStatus,
};

// Additional frontend-specific types
export interface FourierPreset {
  name: string;
  params: Record<string, any>;
}

export interface FourierEngineState {
  selectedScene: Scene | null;
  parameters: Record<string, any>;
  currentVideo: string | null;
  isRendering: boolean;
  previewMode: 'video' | 'interactive' | 'analysis';
}