from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SongCreate(BaseModel):
    title: str
    artist: str
    description: Optional[str] = None

class SongResponse(BaseModel):
    id: int
    title: str
    artist: str
    file_format: str
    duration: float
    file_size: int
    description: Optional[str]
    play_count: int
    like_count: int
    dislike_count: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class SongStats(BaseModel):
    song_id: int
    total_plays: int
    likes: int
    dislikes: int
    net_sentiment: int  # likes - dislikes
    average_listen_duration: float
    play_trend_24h: list  # Plays per hour in last 24h
    play_trend_7d: list   # Plays per day in last 7 days

    class Config:
        from_attributes = True
