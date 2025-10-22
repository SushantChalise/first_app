"""User models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum, Float, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


class UserRole(str, enum.Enum):
    """User role enumeration"""
    ADMIN = "admin"
    MODERATOR = "moderator"
    EXPERT = "expert"
    PREMIUM = "premium"
    FREE = "free"


class UserTier(str, enum.Enum):
    """User subscription tier"""
    FREE = "free"
    DIASPORA_BASIC = "diaspora_basic"  # $5/month
    DIASPORA_PRO = "diaspora_pro"  # $10/month
    BUSINESS = "business"  # Custom pricing
    ENTERPRISE = "enterprise"  # Custom pricing


class User(Base):
    """User model"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)

    # Profile
    full_name = Column(String(255))
    phone = Column(String(20))
    bio = Column(Text)
    avatar_url = Column(String(500))

    # Location & Demographics
    country = Column(String(100))  # Current country
    hometown = Column(String(100))  # Nepal hometown
    district = Column(String(100))  # Nepal district
    timezone = Column(String(50), default="Asia/Kathmandu")

    # User Classification
    role = Column(Enum(UserRole), default=UserRole.FREE)
    tier = Column(Enum(UserTier), default=UserTier.FREE)
    is_diaspora = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)

    # Trust & Reputation
    trust_score = Column(Float, default=50.0)  # 0-100
    prediction_accuracy = Column(Float, default=0.0)  # Percentage
    total_predictions = Column(Integer, default=0)
    correct_predictions = Column(Integer, default=0)

    # Engagement
    total_votes = Column(Integer, default=0)
    total_polls_created = Column(Integer, default=0)
    last_active_at = Column(DateTime)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Subscription
    subscription_started_at = Column(DateTime)
    subscription_expires_at = Column(DateTime)

    # Relationships
    predictions = relationship("PredictionVote", back_populates="user")
    polls_voted = relationship("PollVote", back_populates="user")

    def __repr__(self):
        return f"<User {self.username}>"
