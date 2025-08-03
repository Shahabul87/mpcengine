# MPC Engine - Math/Physics/Chemistry Animation Platform

## Overview
An interactive educational platform that leverages Manim (Mathematical Animation Engine) to create beautiful, customizable animations for math, physics, and chemistry education.

## Why Manim?
- **Proven Technology**: Powers 3Blue1Brown's educational videos
- **Rich Feature Set**: Built-in support for mathematical objects, graphs, 3D scenes
- **Python-based**: Easy integration with our Python backend
- **Community Support**: Active community and extensive documentation
- **High Quality**: Produces professional-grade animations

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                   Frontend (Next.js)                     │
│  ┌─────────────┐  ┌──────────────┐  ┌───────────────┐  │
│  │   UI Layer  │  │ Video Player │  │ Parameter     │  │
│  │ (React/TS)  │  │ Component    │  │ Controls      │  │
│  └─────────────┘  └──────────────┘  └───────────────┘  │
│                                                          │
│  ┌─────────────────────────────────────────────────┐   │
│  │         State Management (Zustand)               │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
                            │
                            │ REST API / WebSocket
                            │
┌─────────────────────────────────────────────────────────┐
│                   Backend (Python)                       │
│  ┌─────────────┐  ┌──────────────┐  ┌───────────────┐  │
│  │   FastAPI   │  │    Manim     │  │   Queue       │  │
│  │   Server    │  │   Renderer   │  │   Worker      │  │
│  └─────────────┘  └──────────────┘  └───────────────┘  │
│                                                          │
│  ┌─────────────────────────────────────────────────┐   │
│  │    Database (PostgreSQL) + Redis (Cache)        │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

## Tech Stack

### Backend
- **Python 3.9+**: Core language
- **Manim CE**: Animation engine
- **FastAPI**: High-performance API framework
- **Celery**: Async task queue for rendering
- **Redis**: Caching and task queue
- **PostgreSQL**: Main database
- **Docker**: Containerization

### Frontend
- **Next.js 14**: React framework
- **TypeScript**: Type safety
- **TailwindCSS**: Styling
- **Prisma**: ORM
- **Zustand**: State management
- **Zod**: Schema validation
- **Video.js**: Video player

## Project Structure

```
mpc-engine/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── endpoints/
│   │   │   │   ├── animations.py
│   │   │   │   ├── scenes.py
│   │   │   │   └── render.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── manim_wrapper.py
│   │   ├── scenes/
│   │   │   ├── math/
│   │   │   │   ├── calculus.py
│   │   │   │   ├── algebra.py
│   │   │   │   └── geometry.py
│   │   │   ├── physics/
│   │   │   │   ├── mechanics.py
│   │   │   │   ├── waves.py
│   │   │   │   └── electromagnetism.py
│   │   │   └── chemistry/
│   │   │       ├── molecules.py
│   │   │       ├── reactions.py
│   │   │       └── orbitals.py
│   │   ├── models/
│   │   └── workers/
│   │       └── render_worker.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── lib/
│   │   ├── store/
│   │   └── types/
│   ├── prisma/
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## Implementation Phases

### Phase 1: Foundation (Week 1)
- [x] Create project documentation
- [ ] Set up development environment
- [ ] Install Manim CE
- [ ] Create basic FastAPI server
- [ ] Set up Next.js project
- [ ] Configure Docker environment

### Phase 2: Manim Integration (Week 2)
- [ ] Create Manim scene wrapper
- [ ] Implement basic animation rendering
- [ ] Set up video file serving
- [ ] Create first demo animations
- [ ] Test rendering pipeline

### Phase 3: Core Features (Weeks 3-4)
- [ ] Build parameter system for animations
- [ ] Create animation queue system
- [ ] Implement caching mechanism
- [ ] Build frontend video player
- [ ] Add animation controls UI

### Phase 4: Subject Modules (Weeks 5-7)
- [ ] Develop math animation library
- [ ] Create physics simulations
- [ ] Build chemistry visualizations
- [ ] Add interactive parameters
- [ ] Create animation catalog

### Phase 5: Advanced Features (Weeks 8-9)
- [ ] Real-time preview (low quality)
- [ ] User authentication
- [ ] Progress tracking
- [ ] Animation sharing
- [ ] Export functionality

### Phase 6: Optimization & Polish (Week 10)
- [ ] Performance optimization
- [ ] UI/UX improvements
- [ ] Documentation
- [ ] Testing suite
- [ ] Deployment preparation

## Key Features

### 1. Parameter-Based Animations
Users can modify animation parameters in real-time:
```python
class ParametricScene(Scene):
    def __init__(self, amplitude=1, frequency=1, **kwargs):
        self.amplitude = amplitude
        self.frequency = frequency
        super().__init__(**kwargs)
```

### 2. Animation Library
Pre-built scenes for common educational topics:
- **Math**: Function graphs, derivatives, integrals, vectors
- **Physics**: Projectile motion, waves, fields, circuits
- **Chemistry**: Molecular structures, reactions, electron orbitals

### 3. Interactive Controls
- Play/Pause/Scrub timeline
- Adjust animation parameters
- Export as video or GIF
- Share animations

### 4. Caching System
- Cache rendered animations
- Reuse animations with same parameters
- Background rendering queue

## API Design

### Endpoints

```
POST   /api/animations/render
GET    /api/animations/{id}
GET    /api/animations/catalog
POST   /api/animations/preview
GET    /api/scenes
GET    /api/scenes/{subject}
POST   /api/scenes/{id}/render
```

### Example Request
```json
{
  "scene_id": "sine_wave",
  "parameters": {
    "amplitude": 2,
    "frequency": 3,
    "duration": 5
  },
  "quality": "1080p",
  "format": "mp4"
}
```

## Database Schema

```prisma
model Animation {
  id          String   @id @default(cuid())
  sceneId     String
  parameters  Json
  videoUrl    String?
  status      Status   @default(PENDING)
  renderTime  Int?
  createdAt   DateTime @default(now())
  
  scene       Scene    @relation(fields: [sceneId], references: [id])
}

model Scene {
  id          String   @id @default(cuid())
  name        String
  subject     Subject
  className   String
  parameters  Json     // Parameter schema
  thumbnail   String?
  animations  Animation[]
}

enum Status {
  PENDING
  RENDERING
  COMPLETED
  FAILED
}

enum Subject {
  MATH
  PHYSICS
  CHEMISTRY
}
```

## Example Manim Scene

```python
from manim import *

class InteractiveSineWave(Scene):
    def __init__(self, amplitude=1, frequency=1, phase=0, **kwargs):
        self.amplitude = amplitude
        self.frequency = frequency
        self.phase = phase
        super().__init__(**kwargs)
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            axis_config={"color": BLUE},
        )
        
        # Create sine function
        sine_func = lambda x: self.amplitude * np.sin(
            self.frequency * x + self.phase
        )
        
        # Create graph
        graph = axes.plot(sine_func, color=YELLOW)
        
        # Add labels
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        
        # Animate
        self.play(Create(axes), Create(labels))
        self.play(Create(graph))
        self.wait(2)
```

## Deployment Strategy

1. **Docker Compose** for development
2. **Kubernetes** for production
3. **CDN** for video delivery
4. **GPU instances** for faster rendering
5. **Auto-scaling** for render workers

## Performance Considerations

- Use low-quality previews for real-time feedback
- Implement smart caching based on parameter similarity
- Use WebGL for simple 2D animations (bypass Manim)
- Queue management for render jobs
- Progressive video loading

## Next Steps

1. Set up development environment
2. Create proof of concept with simple Manim scene
3. Build API endpoint for rendering
4. Create basic frontend with video player
5. Iterate and expand features