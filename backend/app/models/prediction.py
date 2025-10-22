"""Prediction market models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, ForeignKey, Enum, JSON
from sqlalchemy.orm import relationship

from app.core.database import Base


class PredictionStatus(str, enum.Enum):
    """Prediction status"""
    ACTIVE = "active"
    CLOSED = "closed"
    RESOLVED = "resolved"
    CANCELLED = "cancelled"


class PredictionType(str, enum.Enum):
    """Prediction type"""
    BINARY = "binary"  # Yes/No
    TIMELINE = "timeline"  # When will X happen
    MAGNITUDE = "magnitude"  # How much
    MULTIPLE_CHOICE = "multiple_choice"


class OutcomeType(str, enum.Enum):
    """Outcome scenario type"""
    POSITIVE = "positive"
    NEGATIVE = "negative"
    REALISTIC = "realistic"


class Prediction(Base):
    """Prediction market question"""
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    # Question
    question = Column(Text, nullable=False)
    question_nepali = Column(Text)
    description = Column(Text)
    category = Column(String(100))

    # Type & Configuration
    prediction_type = Column(Enum(PredictionType), default=PredictionType.BINARY)
    status = Column(Enum(PredictionStatus), default=PredictionStatus.ACTIVE)

    # Timeline
    created_at = Column(DateTime, default=datetime.utcnow)
    closes_at = Column(DateTime, nullable=False)
    resolves_at = Column(DateTime)
    resolved_at = Column(DateTime)

    # Resolution
    resolution = Column(String(255))  # The actual outcome
    resolution_criteria = Column(Text)
    resolved_by = Column(Integer, ForeignKey("users.id"))
    resolution_source = Column(String(500))  # Link to evidence

    # Statistics
    total_votes = Column(Integer, default=0)
    total_volume = Column(Float, default=0.0)  # If we implement token betting
    view_count = Column(Integer, default=0)

    # Trust
    trust_score = Column(Float, default=50.0)
    creator_id = Column(Integer, ForeignKey("users.id"))

    # Metadata
    tags = Column(JSON)
    related_events = Column(JSON)  # IDs of related news events

    # Relationships
    outcomes = relationship("PredictionOutcome", back_populates="prediction")
    votes = relationship("PredictionVote", back_populates="prediction")

    def __repr__(self):
        return f"<Prediction {self.question[:50]}>"


class PredictionOutcome(Base):
    """Possible outcome for a prediction"""
    __tablename__ = "prediction_outcomes"

    id = Column(Integer, primary_key=True, index=True)
    prediction_id = Column(Integer, ForeignKey("predictions.id"), nullable=False)

    # Outcome Details
    title = Column(String(255), nullable=False)
    description = Column(Text)
    outcome_type = Column(Enum(OutcomeType), nullable=False)

    # Probability
    current_probability = Column(Float, default=33.33)  # For 3-outcome model
    initial_probability = Column(Float, default=33.33)

    # Statistics
    total_votes = Column(Integer, default=0)
    vote_volume = Column(Float, default=0.0)

    # Analysis
    success_factors = Column(JSON)
    risk_factors = Column(JSON)
    historical_precedents = Column(JSON)

    # Resolution
    is_winning_outcome = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    prediction = relationship("Prediction", back_populates="outcomes")
    votes = relationship("PredictionVote", back_populates="outcome")

    def __repr__(self):
        return f"<Outcome {self.title}>"


class PredictionVote(Base):
    """User vote on prediction outcome"""
    __tablename__ = "prediction_votes"

    id = Column(Integer, primary_key=True, index=True)
    prediction_id = Column(Integer, ForeignKey("predictions.id"), nullable=False)
    outcome_id = Column(Integer, ForeignKey("prediction_outcomes.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Vote Details
    confidence = Column(Float, default=50.0)  # 0-100
    amount = Column(Float, default=1.0)  # Voting weight
    reasoning = Column(Text)

    # Result
    was_correct = Column(Boolean)
    points_earned = Column(Float, default=0.0)

    # Timestamps
    voted_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    prediction = relationship("Prediction", back_populates="votes")
    outcome = relationship("PredictionOutcome", back_populates="votes")
    user = relationship("User", back_populates="predictions")

    def __repr__(self):
        return f"<Vote by User {self.user_id} on Prediction {self.prediction_id}>"
