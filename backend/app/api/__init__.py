"""API routers"""

from fastapi import APIRouter

from .endpoints import auth, news, predictions, polls, users

# Create main API router
api_router = APIRouter()

# Include sub-routers
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(news.router, prefix="/news", tags=["News"])
api_router.include_router(predictions.router, prefix="/predictions", tags=["Predictions"])
api_router.include_router(polls.router, prefix="/polls", tags=["Polls & Sentiment"])
