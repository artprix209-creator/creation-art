# Music Platform

A web application for uploading music, tracking play statistics, and engaging with the community through likes, dislikes, and comments.

## Features

- 🎵 Upload multiple audio formats (MP3, WAV, FLAC, OGG)
- 📊 Play statistics with graphs
- 👍 Like/Dislike functionality
- 💬 Comment system
- 📈 Real-time play count tracking

## Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL
- **File Storage**: AWS S3 / Local filesystem
- **Task Queue**: Celery (optional, for background jobs)

### Frontend
- **Framework**: React + TypeScript + Vite
- **UI Components**: React + Tailwind CSS
- **Charts**: Recharts
- **Audio Player**: HTML5 Audio API

## Project Structure

```
music-platform/
├── backend/              # FastAPI application
├── frontend/             # React application
├── docker-compose.yml    # Local development setup
└── docs/                 # Documentation
```

## Quick Start

See individual README files in `backend/` and `frontend/` directories.
