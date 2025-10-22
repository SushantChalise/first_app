"""Public sentiment and polling models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, ForeignKey, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ARRAY

from app.core.database import Base


class PollType(str, enum.Enum):
    """Poll type enumeration"""
    FLASH = "flash"  # 1-6 hours, breaking news
    DELIBERATIVE = "deliberative"  # 24-72 hours, complex issues
    PREDICTIVE = "predictive"  # Ongoing until event
    CONTINUOUS = "continuous"  # Always-on tracking


class PollStatus(str, enum.Enum):
    """Poll status"""
    ACTIVE = "active"
    CLOSED = "closed"
    ARCHIVED = "archived"


class Poll(Base):
    """Polling questions for public sentiment"""
    __tablename__ = "polls"

    id = Column(Integer, primary_key=True, index=True)

    # Question
    question = Column(Text, nullable=False)
    question_nepali = Column(Text)
    description = Column(Text)
    context = Column(Text)  # Pro/con context for deliberative polls

    # Type & Configuration
    poll_type = Column(Enum(PollType), default=PollType.FLASH)
    status = Column(Enum(PollStatus), default=PollStatus.ACTIVE)

    # Timeline
    created_at = Column(DateTime, default=datetime.utcnow)
    opens_at = Column(DateTime, default=datetime.utcnow)
    closes_at = Column(DateTime, nullable=False)

    # Category & Targeting
    category = Column(String(100))
    target_audience = Column(String(100))  # all, diaspora, domestic, region_specific
    region_filter = Column(JSON)  # Geographic targeting

    # Statistics
    total_votes = Column(Integer, default=0)
    unique_voters = Column(Integer, default=0)
    view_count = Column(Integer, default=0)

    # Results Analysis
    consensus_score = Column(Float, default=0.0)  # 0-100, how much agreement
    polarization_score = Column(Float, default=0.0)  # 0-100, how divided
    momentum_score = Column(Float, default=0.0)  # Rate of change

    # Metadata
    created_by = Column(Integer, ForeignKey("users.id"))
    tags = Column(ARRAY(String))
    related_events = Column(JSON)

    # Trust
    trust_score = Column(Float, default=50.0)

    # Relationships
    options = relationship("PollOption", back_populates="poll")
    votes = relationship("PollVote", back_populates="poll")
    snapshots = relationship("SentimentSnapshot", back_populates="poll")

    def __repr__(self):
        return f"<Poll {self.question[:50]}>"


class PollOption(Base):
    """Poll answer option"""
    __tablename__ = "poll_options"

    id = Column(Integer, primary_key=True, index=True)
    poll_id = Column(Integer, ForeignKey("polls.id"), nullable=False)

    # Option Details
    text = Column(String(255), nullable=False)
    text_nepali = Column(String(255))
    description = Column(Text)
    order = Column(Integer, default=0)

    # Statistics
    vote_count = Column(Integer, default=0)
    vote_percentage = Column(Float, default=0.0)

    # Demographics Breakdown
    demographics = Column(JSON)  # Votes by age, location, diaspora status, etc.

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    poll = relationship("Poll", back_populates="options")
    votes = relationship("PollVote", back_populates="option")

    def __repr__(self):
        return f"<PollOption {self.text}>"


class PollVote(Base):
    """User vote on poll"""
    __tablename__ = "poll_votes"

    id = Column(Integer, primary_key=True, index=True)
    poll_id = Column(Integer, ForeignKey("polls.id"), nullable=False)
    option_id = Column(Integer, ForeignKey("poll_options.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Vote Details
    confidence = Column(Float, default=100.0)  # How sure they are
    comment = Column(Text)

    # User Context (for demographics)
    user_country = Column(String(100))
    user_district = Column(String(100))
    user_is_diaspora = Column(Boolean)

    # Timestamps
    voted_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    poll = relationship("Poll", back_populates="votes")
    option = relationship("PollOption", back_populates="votes")
    user = relationship("User", back_populates="polls_voted")

    def __repr__(self):
        return f"<PollVote by User {self.user_id}>"


class SentimentSnapshot(Base):
    """Time-series snapshot of sentiment evolution"""
    __tablename__ = "sentiment_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    poll_id = Column(Integer, ForeignKey("polls.id"), nullable=False)

    # Snapshot Time
    snapshot_at = Column(DateTime, default=datetime.utcnow)

    # Results at this point
    results = Column(JSON)  # {option_id: {count, percentage, demographics}}

    # Analysis
    consensus_score = Column(Float, default=0.0)
    polarization_score = Column(Float, default=0.0)
    leading_option_id = Column(Integer)
    leading_percentage = Column(Float)

    # Demographics at this point
    total_votes = Column(Integer, default=0)
    diaspora_votes = Column(Integer, default=0)
    domestic_votes = Column(Integer, default=0)

    # Relationships
    poll = relationship("Poll", back_populates="snapshots")

    def __repr__(self):
        return f"<SentimentSnapshot for Poll {self.poll_id} at {self.snapshot_at}>"
