from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.song import Song
from app.schemas.song import SongCreate, SongResponse, SongStats
from app.services.song_service import SongService
from typing import List

router = APIRouter()
song_service = SongService()

@router.post("/upload", response_model=SongResponse, status_code=status.HTTP_201_CREATED)
async def upload_song(
    file: UploadFile = File(...),
    title: str = None,
    artist: str = None,
    description: str = None,
    db: Session = Depends(get_db)
):
    """Upload a new music file"""
    try:
        song = await song_service.upload_song(
            file=file,
            title=title,
            artist=artist,
            description=description,
            db=db
        )
        return song
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/", response_model=List[SongResponse])
async def list_songs(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """List all uploaded songs"""
    songs = db.query(Song).offset(skip).limit(limit).all()
    return songs

@router.get("/{song_id}", response_model=SongResponse)
async def get_song(song_id: int, db: Session = Depends(get_db)):
    """Get details of a specific song"""
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    return song

@router.get("/{song_id}/stats", response_model=SongStats)
async def get_song_stats(song_id: int, db: Session = Depends(get_db)):
    """Get play statistics for a song"""
    stats = await song_service.get_song_stats(song_id=song_id, db=db)
    if not stats:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    return stats
