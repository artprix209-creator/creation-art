from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.like import Like
from app.models.song import Song
from app.schemas.like import LikeResponse

router = APIRouter()

@router.post("/song/{song_id}/like", response_model=LikeResponse, status_code=status.HTTP_201_CREATED)
async def like_song(
    song_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """Like a song"""
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    
    # Check if user already liked/disliked
    existing = db.query(Like).filter(
        Like.song_id == song_id,
        Like.user_id == user_id
    ).first()
    
    if existing:
        # Toggle or update
        if existing.is_like:
            db.delete(existing)
            song.like_count -= 1
        else:
            existing.is_like = True
            song.dislike_count -= 1
            song.like_count += 1
    else:
        like = Like(song_id=song_id, user_id=user_id, is_like=True)
        db.add(like)
        song.like_count += 1
    
    db.commit()
    result = db.query(Like).filter(
        Like.song_id == song_id,
        Like.user_id == user_id
    ).first()
    return result or {"song_id": song_id, "is_like": True}

@router.post("/song/{song_id}/dislike", status_code=status.HTTP_201_CREATED)
async def dislike_song(
    song_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """Dislike a song"""
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    
    existing = db.query(Like).filter(
        Like.song_id == song_id,
        Like.user_id == user_id
    ).first()
    
    if existing:
        if not existing.is_like:
            db.delete(existing)
            song.dislike_count -= 1
        else:
            existing.is_like = False
            song.like_count -= 1
            song.dislike_count += 1
    else:
        dislike = Like(song_id=song_id, user_id=user_id, is_like=False)
        db.add(dislike)
        song.dislike_count += 1
    
    db.commit()
    return {"song_id": song_id, "is_like": False}

@router.delete("/song/{song_id}")
async def remove_vote(
    song_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """Remove like/dislike vote"""
    like = db.query(Like).filter(
        Like.song_id == song_id,
        Like.user_id == user_id
    ).first()
    
    if not like:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote not found")
    
    song = db.query(Song).filter(Song.id == song_id).first()
    if like.is_like:
        song.like_count -= 1
    else:
        song.dislike_count -= 1
    
    db.delete(like)
    db.commit()
    return {"message": "Vote removed"}
