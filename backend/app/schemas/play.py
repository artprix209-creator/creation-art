from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PlayCreate(BaseModel):
    song_id: int
    duration_played: Optional[float] = None

class PlayResponse(BaseModel):
    id: int
    song_id: int
    user_id: Optional[int]
    duration_played: Optional[float]
    created_at: datetime

    class Config:
        from_attributes = True
