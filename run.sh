#!/bin/bash

echo "===================================================="
echo "🚀 Starting BuildMind (AI Req2Code Platform)"
echo "===================================================="

# 1. Start Backend in background
echo "📦 Starting FastAPI backend server..."
cd backend
source venv/bin/activate 2>/dev/null || python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt -q
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!
cd ..

# 2. Start Frontend in background
echo "💻 Starting React Vite frontend..."
cd frontend
npm install --silent
npm run dev &
FRONTEND_PID=$!
cd ..

echo "===================================================="
echo "✨ BuildMind is running!"
echo "📡 Backend API:      http://localhost:8000"
echo "📚 Swagger Docs:     http://localhost:8000/docs"
echo "💻 Frontend UI:      http://localhost:5173"
echo "===================================================="
echo "Press [CTRL+C] to stop all servers."

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" SIGINT SIGTERM
wait
