# Music Platform Backend

FastAPI-based REST API for music upload, playback tracking, and community features.

## Setup

### Prerequisites
- Python 3.11+
- PostgreSQL 14+
- pip / poetry

### Installation

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file:

```
DATABASE_URL=postgresql://user:password@localhost/music_platform
SECRET_KEY=your-secret-key-here
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_S3_BUCKET=music-uploads
AWS_REGION=us-east-1
```

### Database Setup

```bash
alembic upgrade head
```

### Run Development Server

```bash
uvicorn app.main:app --reload
```

Server runs at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

## API Endpoints

### Songs
- `POST /api/songs/upload` - Upload a new song
- `GET /api/songs` - List all songs
- `GET /api/songs/{song_id}` - Get song details
- `GET /api/songs/{song_id}/stats` - Get play statistics

### Plays
- `POST /api/plays` - Log a play event

### Likes & Dislikes
- `POST /api/songs/{song_id}/like` - Like a song
- `POST /api/songs/{song_id}/dislike` - Dislike a song
- `DELETE /api/songs/{song_id}/like` - Remove like

### Comments
- `GET /api/songs/{song_id}/comments` - Get comments
- `POST /api/songs/{song_id}/comments` - Add comment
- `DELETE /api/comments/{comment_id}` - Delete comment

## Project Structure

```
backend/
├── app/
│   ├── main.py           # FastAPI app entry point
│   ├── config.py         # Configuration & settings
│   ├── database.py       # Database connection
│   ├── models/           # SQLAlchemy ORM models
│   ├── schemas/          # Pydantic schemas (request/response)
│   ├── routers/          # API route handlers
│   ├── services/         # Business logic
│   ├── utils/            # Utility functions (storage, validation)
│   └── middleware/       # Custom middleware
├── migrations/           # Alembic database migrations
├── tests/                # Unit & integration tests
├── requirements.txt      # Python dependencies
└── .env.example          # Example env file
```
