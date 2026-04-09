# Smart Curriculum Activity & Attendance Web App

This project consists of a FastAPI backend and a Next.js frontend.

## Prerequisites
- Node.js (v18+)
- Python (v3.9+)
- PostgreSQL (Optional, defaults to local/sqlite configuration for demo)

## Quick Start

### 1. Backend Setup
Open a terminal in `backend/`:
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
The API will be available at `http://localhost:8000`.

### 2. Frontend Setup
Open a new terminal in `frontend/`:
```bash
cd frontend
npm install # (If not already installed)
npm run dev
```
The App will be available at `http://localhost:3000`.

## Features
- **Teacher Dashboard**: `/teacher/dashboard` - Generates a dynamic QR code that refreshes every 10s.
- **Student Portal**: `/student/dashboard` - View schedule, get recommendations, and access scanner.
- **Scanner**: `/student/scan` - Scans QR and verifies Geolocation.
- **Classroom**: `/classroom` - Live view of present students.
