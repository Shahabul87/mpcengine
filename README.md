# MPC Engine - Math, Physics, Chemistry Animation Platform

An interactive educational platform that leverages Manim (Mathematical Animation Engine) to create beautiful, customizable animations for math, physics, and chemistry education.

## Features

- **Interactive Animations**: Create and customize animations with real-time parameter adjustments
- **Multi-Subject Support**: Math, Physics, and Chemistry animations
- **High-Quality Rendering**: Powered by Manim for professional-grade animations
- **Web-Based Interface**: Modern UI built with Next.js and TailwindCSS
- **Parameter Controls**: Adjust animation parameters through intuitive UI controls
- **Caching System**: Efficient rendering with automatic caching
- **Multiple Quality Options**: Low, Medium, and High quality rendering

## Tech Stack

### Backend
- Python 3.9+ with FastAPI
- Manim Community Edition
- PostgreSQL & Redis
- Celery for async tasks

### Frontend
- Next.js 14 with TypeScript
- TailwindCSS for styling
- Zustand for state management
- React Player for video playback

## Prerequisites

- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.9+ (for local development)

## Quick Start

1. Clone the repository:
```bash
git clone <repository-url>
cd mpc-engine
```

2. Start the services using Docker Compose:
```bash
docker-compose up -d
```

3. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Local Development

### Backend Setup

1. Create a virtual environment:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Manim dependencies:
```bash
# On Ubuntu/Debian
sudo apt-get install ffmpeg libcairo2-dev libpango1.0-dev

# On macOS
brew install ffmpeg cairo pango
```

4. Run the backend:
```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Create `.env.local` file:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

3. Run the development server:
```bash
npm run dev
```

## Creating New Animations

### 1. Create a new Manim scene:

```python
# backend/app/scenes/math/my_animation.py
from manim import *

class MyAnimation(Scene):
    def __init__(self, param1=1, param2=2, **kwargs):
        self.param1 = param1
        self.param2 = param2
        super().__init__(**kwargs)
    
    def construct(self):
        # Your animation code here
        pass
```

### 2. Register the scene in the API:

```python
# backend/app/api/endpoints/scenes.py
SCENE_CATALOG.append(
    Scene(
        id="my_animation",
        name="My Animation",
        subject="math",
        description="Description of my animation",
        parameters=[
            SceneParameter(
                name="param1",
                type="float",
                default=1,
                description="First parameter",
                min=0,
                max=10
            ),
            # Add more parameters
        ]
    )
)
```

### 3. Add scene mapping:

```python
# backend/app/api/endpoints/animations.py
scene_mapping = {
    # ... existing mappings
    "my_animation": ("app.scenes.math.my_animation", "MyAnimation"),
}
```

## Project Structure

```
mpc-engine/
├── backend/                 # Python/FastAPI backend
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── core/           # Core functionality
│   │   ├── scenes/         # Manim animations
│   │   └── workers/        # Background tasks
│   └── requirements.txt
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # Next.js app directory
│   │   ├── components/    # React components
│   │   ├── lib/           # Utilities and API
│   │   └── store/         # State management
│   └── package.json
├── docker-compose.yml
└── README.md
```

## API Documentation

The API documentation is automatically generated and available at:
http://localhost:8000/docs

Key endpoints:
- `GET /api/v1/scenes` - List available animation scenes
- `POST /api/v1/animations` - Create new animation render job
- `GET /api/v1/animations/{id}` - Get animation status

## Troubleshooting

### Manim Installation Issues
If you encounter issues with Manim installation:
```bash
# Install system dependencies first
sudo apt-get update
sudo apt-get install build-essential python3-dev libcairo2-dev libpango1.0-dev ffmpeg
```

### Docker Memory Issues
Manim rendering can be memory-intensive. Increase Docker memory limit:
- Docker Desktop: Preferences > Resources > Memory: 4GB minimum

### Port Conflicts
If ports are already in use, modify the port mappings in `docker-compose.yml`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.# mpcengine
