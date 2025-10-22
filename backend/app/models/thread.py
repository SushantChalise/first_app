"""Historical threading and pattern recognition models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, ForeignKey, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ARRAY

from app.core.database import Base


class ThreadCategory(str, enum.Enum):
    """Historical thread category"""
    POLITICAL = "political"
    ECONOMIC = "economic"
    INFRASTRUCTURE = "infrastructure"
    SOCIAL_MOVEMENT = "social_movement"
    DISASTER = "disaster"
    POLICY = "policy"
    CORRUPTION = "corruption"
    DEVELOPMENT = "development"


class PatternType(str, enum.Enum):
    """Pattern type"""
    CORRUPTION_SIGNATURE = "corruption_signature"
    POLITICAL_CYCLE = "political_cycle"
    ECONOMIC_PATTERN = "economic_pattern"
    SOCIAL_PATTERN = "social_pattern"
    INFRASTRUCTURE_DELAY = "infrastructure_delay"
    PROTEST_ESCALATION = "protest_escalation"


class HistoricalThread(Base):
    """Historical narrative thread - connects related events over time"""
    __tablename__ = "historical_threads"

    id = Column(Integer, primary_key=True, index=True)

    # Thread Identity
    title = Column(String(500), nullable=False)
    title_nepali = Column(String(500))
    description = Column(Text)
    category = Column(Enum(ThreadCategory), nullable=False)

    # Timeline
    started_at = Column(DateTime, nullable=False)
    latest_update_at = Column(DateTime)
    is_ongoing = Column(Boolean, default=True)

    # Summary
    summary = Column(Text)
    key_actors = Column(JSON)  # People, organizations involved
    key_outcomes = Column(JSON)

    # Analysis
    total_events = Column(Integer, default=0)
    significance_score = Column(Float, default=0.0)  # 0-100
    public_interest = Column(Float, default=0.0)  # View count normalized

    # Tags & Relations
    tags = Column(ARRAY(String))
    related_threads = Column(JSON)  # IDs of related threads

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    events = relationship("NewsEvent", back_populates="thread")
    thread_events = relationship("ThreadEvent", back_populates="thread")

    def __repr__(self):
        return f"<HistoricalThread {self.title}>"


class ThreadEvent(Base):
    """Individual event within a historical thread"""
    __tablename__ = "thread_events"

    id = Column(Integer, primary_key=True, index=True)
    thread_id = Column(Integer, ForeignKey("historical_threads.id"), nullable=False)

    # Event Details
    title = Column(String(500), nullable=False)
    description = Column(Text)
    event_date = Column(DateTime, nullable=False)

    # Significance
    importance = Column(Float, default=50.0)  # 0-100
    turning_point = Column(Boolean, default=False)

    # Context
    actors = Column(JSON)
    outcomes = Column(JSON)
    evidence_urls = Column(JSON)

    # Related
    news_event_ids = Column(JSON)  # IDs of related news events
    previous_event_id = Column(Integer, ForeignKey("thread_events.id"))
    next_event_id = Column(Integer, ForeignKey("thread_events.id"))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    thread = relationship("HistoricalThread", back_populates="thread_events")

    def __repr__(self):
        return f"<ThreadEvent {self.title}>"


class PatternRecognition(Base):
    """Recognized patterns from historical analysis"""
    __tablename__ = "pattern_recognitions"

    id = Column(Integer, primary_key=True, index=True)

    # Pattern Identity
    name = Column(String(255), nullable=False)
    pattern_type = Column(Enum(PatternType), nullable=False)
    description = Column(Text)

    # Pattern Details
    signature_features = Column(JSON)  # What makes this pattern recognizable
    frequency = Column(String(100))  # How often it occurs
    duration_avg = Column(Integer)  # Average duration in days

    # Historical Occurrences
    total_occurrences = Column(Integer, default=0)
    last_occurrence_at = Column(DateTime)
    historical_examples = Column(JSON)  # Thread IDs where this pattern appeared

    # Prediction
    success_rate = Column(Float, default=0.0)  # How predictive this pattern is
    next_steps = Column(JSON)  # What typically happens next
    warning_indicators = Column(JSON)  # Early warning signs

    # Analysis
    confidence_score = Column(Float, default=50.0)  # 0-100
    impact_score = Column(Float, default=0.0)  # Typical impact magnitude

    # Current Detection
    currently_active = Column(Boolean, default=False)
    active_instances = Column(JSON)  # Current threads showing this pattern

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<PatternRecognition {self.name}>"
