# CLAUDE.md - MPC Engine Project Guide

## Project Overview

**MPC Engine** is an interactive educational platform that leverages Manim (Mathematical Animation Engine) to create customizable animations for math, physics, and chemistry education. The system provides a web-based interface where users can select animations, adjust parameters, and view rendered videos.

## Architecture

### Tech Stack
- **Backend**: Python 3.9+ with FastAPI, Manim CE, Celery, Redis, PostgreSQL
- **Frontend**: Next.js 14 with TypeScript, TailwindCSS, Zustand, React Query
- **Infrastructure**: Docker & Docker Compose for development
- **Video Processing**: Manim rendering with caching system

### Key Components
1. **FastAPI Backend**: RESTful API with async task processing
2. **Manim Wrapper**: Custom renderer for parametric animations
3. **Next.js Frontend**: Modern React app with parameter controls
4. **Caching System**: Video caching based on parameter hash
5. **Background Processing**: Celery for async rendering tasks

## Project Structure

```
mpc-engine/
├── backend/
│   ├── app/
│   │   ├── api/endpoints/         # API route handlers
│   │   ├── core/                  # Core utilities and config
│   │   ├── scenes/                # Manim animation scenes
│   │   │   ├── math/             # Mathematical animations
│   │   │   ├── physics/          # Physics simulations
│   │   │   └── chemistry/        # Chemistry visualizations
│   │   ├── models/               # Database models
│   │   └── workers/              # Background task workers
│   ├── static/videos/            # Rendered video cache
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/                  # Next.js app router pages
│   │   ├── components/           # React components
│   │   ├── lib/                  # API utilities
│   │   ├── store/                # Zustand state management
│   │   └── types/                # TypeScript definitions
│   └── package.json
└── docker-compose.yml
```

## Development Patterns & Conventions

### Backend Patterns

#### 1. Scene Implementation Pattern
All Manim scenes follow this standard pattern:

```python
class ExampleScene(Scene):
    def __init__(self, param1=default_value, param2=default_value, **kwargs):
        self.param1 = param1
        self.param2 = param2
        super().__init__(**kwargs)
    
    def construct(self):
        # Manim animation code here
        pass
```

**Key Points:**
- Parameters must have default values
- Always call `super().__init__(**kwargs)`
- Use descriptive parameter names
- Include parameter validation when necessary

#### 2. Scene Registration Pattern
New scenes must be registered in two places:

1. **Scene Catalog** (`app/api/endpoints/scenes.py`):
```python
Scene(
    id="unique_scene_id",
    name="Human Readable Name",
    subject="math|physics|chemistry",
    description="Description of what the animation shows",
    parameters=[
        SceneParameter(
            name="parameter_name",
            type="float|string|boolean|array",
            default=default_value,
            description="Parameter description",
            min=min_value,  # for numeric types
            max=max_value   # for numeric types
        ),
    ]
)
```

2. **Scene Mapping** (`app/api/endpoints/animations.py`):
```python
scene_mapping = {
    "unique_scene_id": ("app.scenes.category.module", "ClassName"),
}
```

#### 3. API Endpoint Patterns
- Use FastAPI dependency injection
- Follow RESTful conventions
- Include proper error handling with HTTPException
- Use Pydantic models for request/response validation
- Implement background tasks for long-running operations

#### 4. Configuration Management
- All settings in `app/core/config.py` using Pydantic BaseSettings
- Environment variables override defaults
- Separate settings for different environments

### Frontend Patterns

#### 1. Component Structure
```typescript
// components/ComponentName.tsx
'use client';

import { useState } from 'react';
// Other imports...

interface ComponentNameProps {
  // Props interface
}

export default function ComponentName({ ...props }: ComponentNameProps) {
  // Component implementation
}
```

#### 2. State Management (Zustand)
- Global state in `store/animationStore.ts`
- Separate actions and state
- Use React Query for server state
- Local state with useState for UI-only state

#### 3. API Integration Pattern
```typescript
// lib/api.ts
export const scenesApi = {
  list: async (subject?: string) => {
    // API call implementation
  },
  // Other API methods...
};

// Component usage
const { data, isLoading, error } = useQuery({
  queryKey: ['scenes', subject],
  queryFn: () => scenesApi.list(subject),
});
```

## Important Implementation Details

### 1. Video Caching System
- Videos are cached based on MD5 hash of scene + parameters
- Cache key format: `md5(scene_name:sorted_parameters).mp4`
- Files stored in `static/videos/` directory
- URLs served as `/static/videos/{cache_key}.mp4`

### 2. Parameter Types and Validation
- **float**: Numeric sliders with min/max validation
- **string**: Text inputs (for colors use hex format: #FF0000)
- **boolean**: Toggle switches
- **array**: JSON arrays for ranges like [-3, 3]

### 3. Quality Settings
- **low_quality** (`-ql`): Fast rendering for previews
- **medium_quality** (`-qm`): Default quality (good balance)
- **high_quality** (`-qh`): High resolution for final output
- **production_quality** (`-qp`): Maximum quality

### 4. Mock Renderer Fallback
When Manim is not installed, the system falls back to a mock renderer that creates test videos. This ensures development can continue without full Manim setup.

## Common Tasks & Workflows

### Adding a New Animation

1. **Create the Manim Scene**:
```bash
# Create new file in appropriate subject folder
touch backend/app/scenes/math/new_animation.py
```

2. **Implement the Scene**:
```python
from manim import *
import numpy as np

class NewAnimation(Scene):
    def __init__(self, parameter1=1.0, parameter2="blue", **kwargs):
        self.parameter1 = parameter1
        self.parameter2 = parameter2
        super().__init__(**kwargs)
    
    def construct(self):
        # Your animation code
        pass
```

3. **Register in Scene Catalog**:
```python
# In app/api/endpoints/scenes.py
SCENE_CATALOG.append(
    Scene(
        id="new_animation",
        name="New Animation",
        subject="math",
        description="Description of the new animation",
        parameters=[
            SceneParameter(
                name="parameter1",
                type="float",
                default=1.0,
                description="First parameter",
                min=0.1,
                max=5.0
            ),
            SceneParameter(
                name="parameter2",
                type="string",
                default="blue",
                description="Color parameter"
            ),
        ]
    )
)
```

4. **Add Scene Mapping**:
```python
# In app/api/endpoints/animations.py
scene_mapping = {
    # ... existing mappings
    "new_animation": ("app.scenes.math.new_animation", "NewAnimation"),
}
```

### Testing Animations

1. **Start the development environment**:
```bash
docker-compose up -d
```

2. **Test API endpoints**:
```bash
# List scenes
curl http://localhost:8000/api/v1/scenes

# Create animation
curl -X POST http://localhost:8000/api/v1/animations \
  -H "Content-Type: application/json" \
  -d '{"scene_id": "sine_wave", "parameters": {"amplitude": 2}}'
```

3. **Use the frontend**:
   - Navigate to http://localhost:3000
   - Select a scene and adjust parameters
   - Click render to test

### Development Setup

1. **Quick start with Docker**:
```bash
docker-compose up -d
```

2. **Local development setup**:
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev
```

## Troubleshooting Guide

### Common Issues

1. **Manim Installation Problems**:
   - Install system dependencies first: `brew install ffmpeg cairo pango` (macOS)
   - Use the mock renderer fallback for development
   - Check Manim documentation for platform-specific issues

2. **LaTeX Rendering Issues**:
   - Some scenes use LaTeX (`MathTex`)
   - Install LaTeX distribution or use non-LaTeX alternatives
   - Non-LaTeX scenes are available (e.g., `quadratic_no_latex`)

3. **Video Not Rendering**:
   - Check backend logs for Manim errors
   - Verify scene mapping exists
   - Ensure parameters match scene constructor
   - Check disk space for video storage

4. **Parameter Validation Errors**:
   - Ensure parameter types match scene expectations
   - Check min/max bounds for numeric parameters
   - Validate array formats for array parameters

### Debug Tools

1. **Backend API docs**: http://localhost:8000/docs
2. **Frontend React Query devtools**: Enabled in development
3. **Backend logs**: `docker-compose logs backend`
4. **Manim output**: Check `/tmp/manim_outputs` directory

## Performance Considerations

### Rendering Optimization
- Use `preview=true` for quick low-quality renders during development
- Implement smart caching to avoid re-rendering identical animations
- Consider using WebGL for simple 2D animations (future enhancement)

### Frontend Performance
- Use React Query for efficient API caching
- Implement parameter debouncing to avoid excessive API calls
- Use proper key props for React lists

### Backend Performance
- Implement proper background task queuing with Celery
- Use Redis for caching and session storage
- Optimize database queries with proper indexing

## Hydration Mismatch Prevention (CRITICAL)

### Understanding Hydration Mismatches
Hydration mismatches occur when server-rendered HTML differs from client-rendered HTML, causing React to throw errors and potentially breaking the application. This is especially common in Next.js applications.

### Common Causes and Solutions

#### 1. Non-Deterministic Values
**Problem**: Using `Math.random()`, `Date.now()`, `new Date()`, or other time-based values that differ between server and client.

**❌ NEVER do this:**
```javascript
const [randomId] = useState(Math.random());
const [timestamp] = useState(Date.now());
const particles = Array.from({ length: 10 }, () => ({
  x: Math.random() * 100,
  y: Math.random() * 100
}));
```

**✅ ALWAYS do this:**
```javascript
// Use deterministic seeded random for consistent values
const particles = useMemo(() => {
  const seed = 12345;
  let randomSeed = seed;
  
  const seededRandom = () => {
    randomSeed = (randomSeed * 9301 + 49297) % 233280;
    return randomSeed / 233280;
  };

  return Array.from({ length: 10 }, (_, i) => ({
    id: i,
    x: seededRandom() * 100,
    y: seededRandom() * 100
  }));
}, []);

// Use stable ID counters instead of timestamps
const idCounterRef = useRef(100);
const generateId = () => ++idCounterRef.current;
```

#### 2. Browser-Only APIs
**Problem**: Using `window`, `document`, `navigator`, `localStorage`, etc. during initial render.

**❌ NEVER do this:**
```javascript
const [windowWidth] = useState(window.innerWidth);
const [theme] = useState(localStorage.getItem('theme'));
```

**✅ ALWAYS do this:**
```javascript
// Use ClientOnly wrapper for browser-specific content
import ClientOnly from '@/components/ClientOnly';

<ClientOnly fallback={<div>Loading...</div>}>
  <ComponentThatUsesWindow />
</ClientOnly>

// Or check if mounted first
const [windowWidth, setWindowWidth] = useState(0);
const [isMounted, setIsMounted] = useState(false);

useEffect(() => {
  setIsMounted(true);
  setWindowWidth(window.innerWidth);
}, []);

if (!isMounted) return <div>Loading...</div>;
```

#### 3. Dynamic Content Generation
**Problem**: Generating different content on server vs client.

**❌ NEVER do this:**
```javascript
const [items] = useState(() => {
  const count = Math.floor(Math.random() * 10);
  return Array.from({ length: count }, (_, i) => `Item ${i}`);
});
```

**✅ ALWAYS do this:**
```javascript
// Use stable, deterministic content
const items = useMemo(() => {
  return Array.from({ length: 5 }, (_, i) => `Item ${i}`);
}, []);

// Or use ClientOnly for truly dynamic content
<ClientOnly>
  <DynamicContentComponent />
</ClientOnly>
```

### Required Components for Hydration Safety

#### ClientOnly Component
Create and use this component for any content that must only render on the client:

```typescript
// /src/components/ClientOnly.tsx
'use client';

import { useState, useEffect } from 'react';

interface ClientOnlyProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

export default function ClientOnly({ children, fallback = null }: ClientOnlyProps) {
  const [hasMounted, setHasMounted] = useState(false);

  useEffect(() => {
    setHasMounted(true);
  }, []);

  if (!hasMounted) {
    return fallback as React.ReactElement;
  }

  return children as React.ReactElement;
}
```

#### NoSSR Component
Alternative name for ClientOnly for clarity:

```typescript
// /src/components/NoSSR.tsx
'use client';

import { useState, useEffect } from 'react';

interface NoSSRProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

export default function NoSSR({ children, fallback }: NoSSRProps) {
  const [isMounted, setIsMounted] = useState(false);

  useEffect(() => {
    setIsMounted(true);
  }, []);

  if (!isMounted) {
    return fallback ? (fallback as React.ReactElement) : <div suppressHydrationWarning />;
  }

  return <>{children}</>;
}
```

### Development Guidelines

#### 1. Always Test SSR
- Run `npm run build && npm start` regularly to test production builds
- Check for hydration warnings in browser console
- Test with JavaScript disabled to see server-rendered content

#### 2. Component Checklist
Before creating any component, ask:
- Does this component use browser APIs? → Wrap with ClientOnly
- Does this component generate random values? → Use seeded random or stable values
- Does this component use current time/date? → Use stable time or ClientOnly
- Does this component have different server/client behavior? → Use ClientOnly

#### 3. Animation Components
For animated components that need deterministic initial states:

```typescript
// ✅ Good: Deterministic particle system
const particles = useMemo(() => {
  const seed = 12345; // Use component-specific seed
  let randomSeed = seed;
  
  const seededRandom = () => {
    randomSeed = (randomSeed * 9301 + 49297) % 233280;
    return randomSeed / 233280;
  };

  return Array.from({ length: 20 }, (_, i) => ({
    id: i,
    initialX: seededRandom() * 800,
    initialY: seededRandom() * 600,
    // ... other properties
  }));
}, []);
```

#### 4. Form Components
For forms with dynamic default values:

```typescript
// ✅ Good: Stable form initialization
const [formData, setFormData] = useState({
  id: '', // Will be set after mount
  name: '',
  // ... other fields
});

useEffect(() => {
  // Set dynamic values after mount
  setFormData(prev => ({
    ...prev,
    id: `form_${Date.now()}` // Safe to use after mount
  }));
}, []);
```

### Debugging Hydration Issues

#### 1. Console Warnings
Look for these warnings in browser console:
- "Warning: Text content did not match"
- "Warning: Expected server HTML to contain"
- "Hydration failed because the initial UI does not match"

#### 2. React DevTools
- Install React DevTools browser extension
- Look for red highlights indicating hydration mismatches
- Check component props/state differences between server and client

#### 3. Selective Disabling
Temporarily disable SSR for specific components to isolate issues:

```typescript
// Temporary debugging - remove suppressHydrationWarning in production
<div suppressHydrationWarning>
  <ProblematicComponent />
</div>
```

### Emergency Fixes

If you encounter hydration mismatches during development:

1. **Immediate**: Wrap the problematic component with ClientOnly
2. **Investigation**: Identify the root cause (random values, browser APIs, etc.)
3. **Proper Fix**: Implement deterministic alternative or proper client-only handling
4. **Testing**: Verify fix with production build

### Mandatory Practices

1. **NEVER** use `Math.random()`, `Date.now()`, or `new Date()` in component initialization
2. **ALWAYS** wrap browser API usage with ClientOnly or proper mounting checks
3. **ALWAYS** use deterministic values for server-rendered content
4. **ALWAYS** test production builds before deploying
5. **NEVER** ignore hydration warnings - fix them immediately

This section is CRITICAL for maintaining application stability. Hydration mismatches can cause:
- Application crashes
- Inconsistent UI behavior
- SEO issues
- Performance problems
- User experience degradation

**When in doubt, use ClientOnly wrapper - it's better to be safe than to break the application.**

### Framer Motion Specific Solutions

Framer Motion can cause hydration mismatches because it adds classes like "hydrated" on the client side. To prevent this:

#### 1. Use Dynamic Imports for Framer Motion Components
```typescript
// Instead of direct imports
import PhysicsHero from '@/components/physics/PhysicsHero';

// Use dynamic imports with ssr: false
const PhysicsHero = dynamic(() => import('@/components/physics/PhysicsHero'), {
  ssr: false,
  loading: () => (
    <div className="loading-placeholder">
      Loading animation...
    </div>
  )
});
```

#### 2. Next.js Configuration for Framer Motion
```javascript
// next.config.js
const nextConfig = {
  experimental: {
    optimizePackageImports: ['framer-motion'],
  },
  // Remove 'output: standalone' if present - it can cause hydration issues
};
```

#### 3. Component Structure for Animated Components
```typescript
// components/AnimatedComponent.tsx
'use client';

import { motion } from 'framer-motion';
import { createDeterministicParticles } from '@/utils/hydration-safe';

export default function AnimatedComponent() {
  // Use deterministic values for initial states
  const particles = useMemo(() => {
    return createDeterministicParticles(20, { width: 800, height: 600 }, 12345);
  }, []);

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.5 }}
    >
      {/* Content */}
    </motion.div>
  );
}
```

#### 4. Page-Level Implementation
```typescript
// app/physics/page.tsx
'use client';

import dynamic from 'next/dynamic';

// Dynamic imports prevent SSR hydration mismatches
const PhysicsHero = dynamic(() => import('@/components/physics/PhysicsHero'), {
  ssr: false,
  loading: () => <LoadingComponent />
});

export default function PhysicsPage() {
  return (
    <div>
      <PhysicsHero />
    </div>
  );
}
```

This approach ensures:
- No hydration mismatches from Framer Motion
- Smooth loading experience with proper fallbacks
- Better performance through code splitting
- Maintains all animation functionality on client side

## Security Considerations

- Validate all user inputs before passing to Manim
- Sanitize file paths and prevent directory traversal
- Implement rate limiting for rendering endpoints
- Use secure defaults for all configuration options
- Validate parameter expressions to prevent code injection

## Testing Strategies

### Backend Testing
- Unit tests for scene parameter validation
- Integration tests for rendering pipeline
- API endpoint testing with pytest
- Mock renderer tests for development

### Frontend Testing
- Component testing with React Testing Library
- API integration testing
- Parameter control validation
- State management testing

## Future Enhancements

### Planned Features
- Real-time preview with WebGL fallback
- User authentication and animation sharing
- Advanced parameter types (functions, equations)
- Animation export in multiple formats
- Performance monitoring and analytics

### Architecture Improvements
- Microservices architecture for scaling
- GPU-accelerated rendering
- CDN integration for video delivery
- Kubernetes deployment configuration

## Environment Variables

### Backend
```env
API_V1_STR=/api/v1
DATABASE_URL=postgresql://user:password@localhost/mpc_engine
REDIS_URL=redis://localhost:6379
MANIM_OUTPUT_DIR=/tmp/manim_outputs
VIDEO_STORAGE_PATH=./static/videos
CELERY_BROKER_URL=redis://localhost:6379/0
```

### Frontend
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Key Dependencies

### Backend Critical Dependencies
- `fastapi`: Web framework
- `manim`: Animation engine
- `celery`: Background tasks
- `redis`: Caching and queuing
- `uvicorn`: ASGI server

### Frontend Critical Dependencies
- `next`: React framework
- `@tanstack/react-query`: Server state management
- `zustand`: Client state management
- `react-player`: Video playback

## Deployment Notes

### Docker Production Setup
- Use multi-stage builds for smaller images
- Configure proper environment variables
- Set up volume mounts for persistent storage
- Configure reverse proxy (nginx) for production

### Scaling Considerations
- Separate render workers from API servers
- Use shared storage for video files
- Implement proper load balancing
- Monitor memory usage during rendering

---

This guide should provide future AI assistants with comprehensive context for working effectively on the MPC Engine project. The patterns and conventions outlined here ensure consistency and maintainability across the codebase.