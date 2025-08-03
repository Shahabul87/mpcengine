#!/bin/bash

echo "🚀 MPC Engine Local Development Setup"
echo "===================================="

# Backend setup
echo "📦 Setting up Backend..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install basic dependencies first
echo "Installing basic dependencies..."
pip install fastapi "uvicorn[standard]" python-multipart python-dotenv

echo "⚠️  Note: Manim installation requires system dependencies."
echo "   You may need to install: brew install cairo pango ffmpeg"
echo "   Then run: pip install manim"

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env file - please update with your settings"
fi

# Start backend
echo ""
echo "Starting backend server..."
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

cd ..

# Frontend setup
echo ""
echo "📦 Setting up Frontend..."
cd frontend

# Install dependencies
if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
fi

# Start frontend
echo ""
echo "Starting frontend..."
npm run dev &
FRONTEND_PID=$!

cd ..

# Summary
echo ""
echo "✨ Setup complete!"
echo ""
echo "📌 Access the application at:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend API: http://localhost:8000"
echo "   - API Docs: http://localhost:8000/docs"
echo ""
echo "⚠️  Note: Without Manim installed, animations won't render."
echo "   To install Manim:"
echo "   1. brew install cairo pango ffmpeg pkg-config"
echo "   2. cd backend && source venv/bin/activate && pip install manim"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for interrupt
wait