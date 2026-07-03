from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Song(Base):
    __tablename__ = "songs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    artist = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)  # S3 URL or local path
    duration = Column(Float)  # Duration in seconds
    file_format = Column(String(10))  # mp3, wav, flac, ogg
    file_size = Column(Integer)  # Size in bytes
    description = Column(Text)
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    play_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    dislike_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    plays = relationship("Play", back_populates="song", cascade="all, delete-orphan")
    likes = relationship("Like", back_populates="song", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="song", cascade="all, delete-orphan")
