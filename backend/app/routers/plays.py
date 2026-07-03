from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.play import Play
from app.schemas.play import PlayCreate, PlayResponse
from app.models.song import Song

router = APIRouter()

@router.post("/", response_model=PlayResponse, status_code=status.HTTP_201_CREATED)
async def log_play(
    play: PlayCreate,
    db: Session = Depends(get_db)
):
    """Log a play event"""
    # Verify song exists
    song = db.query(Song).filter(Song.id == play.song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    
    # Create play record
    db_play = Play(
        song_id=play.song_id,
        duration_played=play.duration_played
    )
    db.add(db_play)
    
    # Increment play count
    song.play_count += 1
    db.commit()
    db.refresh(db_play)
    return db_play

@router.get("/song/{song_id}")
async def get_song_plays(
    song_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all play records for a song"""
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    
    plays = db.query(Play).filter(Play.song_id == song_id).offset(skip).limit(limit).all()
    return plays
