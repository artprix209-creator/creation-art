from sqlalchemy import Column, Integer, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Play(Base):
    __tablename__ = "plays"

    id = Column(Integer, primary_key=True, index=True)
    song_id = Column(Integer, ForeignKey("songs.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)  # Nullable for anonymous plays
    duration_played = Column(Float)  # Seconds played
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    song = relationship("Song", back_populates="plays")
