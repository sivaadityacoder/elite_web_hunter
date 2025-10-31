#!/bin/bash

echo "🚀 Starting Elite Web Hunter Full Stack Application..."
echo "This will start both backend and frontend servers"

# Start backend in background
echo "🔧 Starting Backend API..."
cd api
source ../api_env/bin/activate && python main.py &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start frontend
echo "⚛️ Starting Frontend..."
cd ../web_interface
npm start &
FRONTEND_PID=$!

echo ""
echo "✅ Both servers are starting..."
echo "🌐 Frontend: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for user interrupt
trap 'echo "Stopping servers..."; kill $BACKEND_PID $FRONTEND_PID; exit' INT
wait