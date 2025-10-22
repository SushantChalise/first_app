"""Prediction schemas"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

from app.models.prediction import PredictionStatus, PredictionType, OutcomeType


class PredictionOutcomeCreate(BaseModel):
    """Schema for creating prediction outcome"""
    title: str
    description: Optional[str] = None
    outcome_type: OutcomeType


class PredictionOutcomeResponse(BaseModel):
    """Schema for prediction outcome response"""
    id: int
    title: str
    description: Optional[str]
    outcome_type: OutcomeType
    current_probability: float
    total_votes: int

    class Config:
        from_attributes = True


class PredictionCreate(BaseModel):
    """Schema for creating a prediction"""
    question: str
    question_nepali: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    prediction_type: PredictionType = PredictionType.BINARY
    closes_at: datetime
    resolution_criteria: Optional[str] = None
    outcomes: List[PredictionOutcomeCreate]


class PredictionResponse(BaseModel):
    """Schema for prediction response"""
    id: int
    question: str
    description: Optional[str]
    category: Optional[str]
    prediction_type: PredictionType
    status: PredictionStatus
    total_votes: int
    view_count: int
    trust_score: float
    created_at: datetime
    closes_at: datetime
    outcomes: List[PredictionOutcomeResponse]

    class Config:
        from_attributes = True


class PredictionVoteCreate(BaseModel):
    """Schema for creating a prediction vote"""
    outcome_id: int
    confidence: float = 50.0
    reasoning: Optional[str] = None


class PredictionVoteResponse(BaseModel):
    """Schema for prediction vote response"""
    id: int
    prediction_id: int
    outcome_id: int
    user_id: int
    confidence: float
    voted_at: datetime

    class Config:
        from_attributes = True
