import os
import shutil
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.song import Song
from app.models.play import Play
from app.config import settings
from app.schemas.song import SongStats
from datetime import datetime, timedelta
from sqlalchemy import func, and_

class SongService:
    def __init__(self):
        # Create upload directory if it doesn't exist
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    async def upload_song(
        self,
        file: UploadFile,
        title: str,
        artist: str,
        description: str,
        db: Session
    ) -> Song:
        """Upload a music file and store metadata"""
        
        # Validate file type
        file_ext = file.filename.split('.')[-1].lower()
        if file_ext not in settings.ALLOWED_FORMATS:
            raise ValueError(f"File format .{file_ext} not allowed. Allowed: {settings.ALLOWED_FORMATS}")
        
        # Read file and check size
        file_content = await file.read()
        file_size = len(file_content)
        
        if file_size > settings.MAX_FILE_SIZE_MB * 1024 * 1024:
            raise ValueError(f"File size exceeds {settings.MAX_FILE_SIZE_MB}MB limit")
        
        # Save file
        file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as f:
            f.write(file_content)
        
        # Create database record
        song = Song(
            title=title or file.filename,
            artist=artist or "Unknown",
            file_path=file_path,
            file_format=file_ext,
            file_size=file_size,
            description=description,
            duration=0,  # TODO: Extract from file
            uploaded_by=1  # TODO: Get from auth
        )
        
        db.add(song)
        db.commit()
        db.refresh(song)
        return song
    
    async def get_song_stats(self, song_id: int, db: Session) -> SongStats:
        """Get play statistics for a song"""
        song = db.query(Song).filter(Song.id == song_id).first()
        if not song:
            return None
        
        # Get play data for trends
        now = datetime.utcnow()
        plays_24h = db.query(Play).filter(
            and_(
                Play.song_id == song_id,
                Play.created_at >= now - timedelta(hours=24)
            )
        ).all()
        
        plays_7d = db.query(Play).filter(
            and_(
                Play.song_id == song_id,
                Play.created_at >= now - timedelta(days=7)
            )
        ).all()
        
        # Calculate average listen duration
        avg_duration = db.query(func.avg(Play.duration_played)).filter(
            Play.song_id == song_id
        ).scalar() or 0
        
        return SongStats(
            song_id=song_id,
            total_plays=song.play_count,
            likes=song.like_count,
            dislikes=song.dislike_count,
            net_sentiment=song.like_count - song.dislike_count,
            average_listen_duration=float(avg_duration),
            play_trend_24h=[len([p for p in plays_24h if (p.created_at.hour == h)]) for h in range(24)],
            play_trend_7d=[len([p for p in plays_7d if (p.created_at.day == (now - timedelta(days=d)).day)]) for d in range(7)]
        )
