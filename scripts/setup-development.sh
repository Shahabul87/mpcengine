#!/bin/bash

# Development Environment Setup Script
set -e

echo "🚀 Setting up MPC Engine Development Environment"

# Check required tools
command -v docker >/dev/null 2>&1 || { echo "❌ Docker is required but not installed. Aborting." >&2; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo "❌ Docker Compose is required but not installed. Aborting." >&2; exit 1; }

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p logs backups uploads static/videos

# Set up environment file
echo "⚙️ Setting up environment configuration..."
if [ ! -f .env.development ]; then
    echo "✅ .env.development already exists"
else
    echo "📝 Creating .env.development file..."
fi

# Set correct permissions
echo "🔐 Setting file permissions..."
chmod 755 scripts/*.sh
chmod 600 .env.* 2>/dev/null || true

# Build development containers
echo "🏗️ Building development containers..."
docker-compose -f docker-compose.development.yml build

# Start development services
echo "🚀 Starting development services..."
docker-compose -f docker-compose.development.yml up -d postgres-dev redis-dev

# Wait for databases to be ready
echo "⏳ Waiting for databases to be ready..."
sleep 10

# Run database migrations
echo "🗃️ Running database migrations..."
docker-compose -f docker-compose.development.yml run --rm backend-dev python -c "
from app.core.database import engine
from app.models import Base
Base.metadata.create_all(bind=engine)
print('✅ Database tables created')
"

# Seed database with test data
echo "🌱 Seeding database with test data..."
docker-compose -f docker-compose.development.yml run --rm backend-dev python -c "
from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

db = SessionLocal()
test_user = User(
    email='admin@mpcengine.dev',
    hashed_password=get_password_hash('admin123'),
    is_active=True,
    is_superuser=True
)
db.add(test_user)
db.commit()
print('✅ Test user created: admin@mpcengine.dev / admin123')
db.close()
"

# Start all development services
echo "🚀 Starting all development services..."
docker-compose -f docker-compose.development.yml up -d

# Wait for services to be ready
echo "⏳ Waiting for all services to be ready..."
sleep 30

# Check service health
echo "🏥 Checking service health..."

# Check backend
if curl -f http://localhost:8000/health >/dev/null 2>&1; then
    echo "✅ Backend is healthy"
else
    echo "❌ Backend health check failed"
fi

# Check frontend
if curl -f http://localhost:3000 >/dev/null 2>&1; then
    echo "✅ Frontend is healthy"
else
    echo "❌ Frontend health check failed"
fi

# Check database
if docker-compose -f docker-compose.development.yml exec -T postgres-dev pg_isready -U dev_user >/dev/null 2>&1; then
    echo "✅ Database is healthy"
else
    echo "❌ Database health check failed"
fi

# Display service URLs
echo ""
echo "🎉 Development environment is ready!"
echo ""
echo "📍 Service URLs:"
echo "   Frontend:     http://localhost:3000"
echo "   Backend API:  http://localhost:8000"
echo "   API Docs:     http://localhost:8000/docs"
echo "   PgAdmin:      http://localhost:5050 (admin@mpcengine.dev / admin)"
echo "   Flower:       http://localhost:5555"
echo "   MailHog:      http://localhost:8025"
echo ""
echo "🔧 Development Commands:"
echo "   View logs:    docker-compose -f docker-compose.development.yml logs -f"
echo "   Stop:         docker-compose -f docker-compose.development.yml down"
echo "   Restart:      docker-compose -f docker-compose.development.yml restart"
echo "   Shell:        docker-compose -f docker-compose.development.yml exec backend-dev bash"
echo ""
echo "🧪 Test Fourier Engine:"  
echo "   Visit:        http://localhost:3000/fourier"
echo "   API Test:     curl http://localhost:8000/api/v1/scenes | jq '.[] | select(.id | contains(\"fourier\"))'"
echo ""
echo "📚 Useful Development Tips:"
echo "   - Hot reload is enabled for both frontend and backend"
echo "   - Debug port 5678 is available for Python debugging"
echo "   - Database data persists between restarts"
echo "   - Check logs if services don't seem to be working"
echo ""

# Check if user wants to run tests
read -p "🧪 Would you like to run the test suite? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🧪 Running test suite..."
    docker-compose -f docker-compose.development.yml exec -T backend-dev pytest tests/ -v
fi

echo "✨ Development environment setup complete!"