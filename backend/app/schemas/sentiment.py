"""Sentiment and polling schemas"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

from app.models.sentiment import PollType, PollStatus


class PollOptionCreate(BaseModel):
    """Schema for creating poll option"""
    text: str
    text_nepali: Optional[str] = None
    description: Optional[str] = None
    order: int = 0


class PollOptionResponse(BaseModel):
    """Schema for poll option response"""
    id: int
    text: str
    text_nepali: Optional[str]
    vote_count: int
    vote_percentage: float

    class Config:
        from_attributes = True


class PollCreate(BaseModel):
    """Schema for creating a poll"""
    question: str
    question_nepali: Optional[str] = None
    description: Optional[str] = None
    context: Optional[str] = None
    poll_type: PollType = PollType.FLASH
    closes_at: datetime
    category: Optional[str] = None
    target_audience: str = "all"
    options: List[PollOptionCreate]


class PollResponse(BaseModel):
    """Schema for poll response"""
    id: int
    question: str
    question_nepali: Optional[str]
    description: Optional[str]
    poll_type: PollType
    status: PollStatus
    total_votes: int
    unique_voters: int
    consensus_score: float
    polarization_score: float
    created_at: datetime
    closes_at: datetime
    options: List[PollOptionResponse]

    class Config:
        from_attributes = True


class PollVoteCreate(BaseModel):
    """Schema for creating a poll vote"""
    option_id: int
    confidence: float = 100.0
    comment: Optional[str] = None


class PollVoteResponse(BaseModel):
    """Schema for poll vote response"""
    id: int
    poll_id: int
    option_id: int
    user_id: int
    confidence: float
    voted_at: datetime

    class Config:
        from_attributes = True
