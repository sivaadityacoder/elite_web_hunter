#!/bin/bash

# Elite Web Hunter v3.0 - Full Stack Setup Script
echo "🚀 Setting up Elite Web Hunter v3.0 Full Stack Application"

# Install Python Backend Dependencies
echo "📦 Installing Backend Dependencies..."
cd api
pip install -r requirements.txt
cd ..

# Install React Frontend Dependencies
echo "⚛️ Installing Frontend Dependencies..."
cd web_interface
npm install
cd ..

# Make scripts executable
chmod +x start_backend.sh
chmod +x start_frontend.sh
chmod +x start_fullstack.sh

echo "✅ Setup complete!"
echo ""
echo "🔧 Available commands:"
echo "  ./start_backend.sh   - Start FastAPI backend server"
echo "  ./start_frontend.sh  - Start React development server"
echo "  ./start_fullstack.sh - Start both backend and frontend"
echo ""
echo "🌐 Application URLs:"
echo "  Frontend: http://localhost:3000"
echo "  Backend API: http://localhost:8000"
echo "  API Documentation: http://localhost:8000/docs"