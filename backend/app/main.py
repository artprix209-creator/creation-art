from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.database import engine, Base
from app.config import settings
from app.routers import songs, plays, comments, likes
import logging

logger = logging.getLogger(__name__)

# Create database tables on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created")
    yield
    # Shutdown: Add cleanup here if needed
    logger.info("Application shutting down")

app = FastAPI(
    title="Music Platform API",
    description="API for music uploads, play tracking, and community features",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(songs.router, prefix="/api/songs", tags=["songs"])
app.include_router(plays.router, prefix="/api/plays", tags=["plays"])
app.include_router(comments.router, prefix="/api/comments", tags=["comments"])
app.include_router(likes.router, prefix="/api/likes", tags=["likes"])

@app.get("/")
async def root():
    return {"message": "Welcome to Music Platform API"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}
