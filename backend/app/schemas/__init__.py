"""Pydantic schemas for request/response validation"""

from .user import (
    UserCreate,
    UserLogin,
    UserResponse,
    UserUpdate,
    Token,
)
from .news import (
    NewsEventCreate,
    NewsEventResponse,
    NewsSourceCreate,
    NewsSourceResponse,
)
from .prediction import (
    PredictionCreate,
    PredictionResponse,
    PredictionVoteCreate,
    PredictionVoteResponse,
)
from .sentiment import (
    PollCreate,
    PollResponse,
    PollVoteCreate,
    PollVoteResponse,
)

__all__ = [
    # User schemas
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "UserUpdate",
    "Token",
    # News schemas
    "NewsEventCreate",
    "NewsEventResponse",
    "NewsSourceCreate",
    "NewsSourceResponse",
    # Prediction schemas
    "PredictionCreate",
    "PredictionResponse",
    "PredictionVoteCreate",
    "PredictionVoteResponse",
    # Sentiment schemas
    "PollCreate",
    "PollResponse",
    "PollVoteCreate",
    "PollVoteResponse",
]
