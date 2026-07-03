from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.comment import Comment
from app.models.song import Song
from app.schemas.comment import CommentCreate, CommentResponse
from typing import List

router = APIRouter()

@router.get("/song/{song_id}", response_model=List[CommentResponse])
async def get_song_comments(
    song_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get all comments for a song"""
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    
    comments = db.query(Comment).filter(
        Comment.song_id == song_id
    ).order_by(Comment.created_at.desc()).offset(skip).limit(limit).all()
    return comments

@router.post("/song/{song_id}", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
async def create_comment(
    song_id: int,
    user_id: int,
    comment: CommentCreate,
    db: Session = Depends(get_db)
):
    """Add a comment to a song"""
    song = db.query(Song).filter(Song.id == song_id).first()
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    
    db_comment = Comment(
        song_id=song_id,
        user_id=user_id,
        text=comment.text
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(
    comment_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """Delete a comment"""
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    
    if comment.user_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this comment")
    
    db.delete(comment)
    db.commit()
    return None
