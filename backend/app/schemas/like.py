from pydantic import BaseModel
from datetime import datetime

class LikeResponse(BaseModel):
    song_id: int
    is_like: bool  # True = like, False = dislike
    created_at: datetime

    class Config:
        from_attributes = True
