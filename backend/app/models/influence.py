"""Influence tracking models - Experts and Doers"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, ForeignKey, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ARRAY

from app.core.database import Base


class ExpertDomain(str, enum.Enum):
    """Expert domain classification"""
    POLITICAL_ANALYSIS = "political_analysis"
    ECONOMIC_FORECASTING = "economic_forecasting"
    INFRASTRUCTURE = "infrastructure"
    SOCIAL_SCIENCE = "social_science"
    ENVIRONMENTAL = "environmental"
    LEGAL = "legal"
    HEALTH = "health"
    EDUCATION = "education"
    TECHNOLOGY = "technology"
    SECURITY = "security"


class ImpactCategory(str, enum.Enum):
    """Doer impact category"""
    POLITICAL = "political"
    ECONOMIC = "economic"
    SOCIAL = "social"
    INFRASTRUCTURE = "infrastructure"
    ENVIRONMENTAL = "environmental"
    HUMANITARIAN = "humanitarian"


class Expert(Base):
    """Expert recognition and tracking"""
    __tablename__ = "experts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    # Identity
    name = Column(String(255), nullable=False)
    name_nepali = Column(String(255))
    title = Column(String(255))
    organization = Column(String(255))

    # Credentials
    education = Column(JSON)  # List of degrees
    certifications = Column(JSON)
    publications = Column(JSON)
    experience_years = Column(Integer)

    # Domains
    primary_domain = Column(Enum(ExpertDomain), nullable=False)
    secondary_domains = Column(ARRAY(String))
    specializations = Column(ARRAY(String))

    # Performance Metrics
    prediction_accuracy = Column(Float, default=0.0)  # Overall percentage
    total_predictions = Column(Integer, default=0)
    correct_predictions = Column(Integer, default=0)

    analysis_quality = Column(Float, default=50.0)  # Community rating 0-100
    consistency_score = Column(Float, default=50.0)
    innovation_index = Column(Float, default=50.0)

    # Influence
    trust_score = Column(Float, default=50.0)
    follower_count = Column(Integer, default=0)
    citation_count = Column(Integer, default=0)
    policy_influence_count = Column(Integer, default=0)

    # Engagement
    total_analyses = Column(Integer, default=0)
    total_predictions = Column(Integer, default=0)
    last_active_at = Column(DateTime)

    # Verification
    is_verified = Column(Boolean, default=False)
    verified_at = Column(DateTime)
    verified_by = Column(String(255))

    # Social
    twitter_handle = Column(String(100))
    linkedin_url = Column(String(500))
    website = Column(String(500))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Expert {self.name}>"


class Doer(Base):
    """Doer identification - people who make things happen"""
    __tablename__ = "doers"

    id = Column(Integer, primary_key=True, index=True)

    # Identity
    name = Column(String(255), nullable=False)
    name_nepali = Column(String(255))
    title = Column(String(255))
    organization = Column(String(255))

    # Classification
    category = Column(Enum(ImpactCategory), nullable=False)
    subcategory = Column(String(100))

    # Profile
    bio = Column(Text)
    photo_url = Column(String(500))
    location = Column(String(255))

    # Impact Tracking
    total_impact_score = Column(Float, default=0.0)
    current_projects = Column(Integer, default=0)
    completed_projects = Column(Integer, default=0)

    # Trust & Recognition
    trust_score = Column(Float, default=50.0)
    community_recognition = Column(Float, default=0.0)
    government_recognition = Column(Boolean, default=False)

    # Social
    twitter_handle = Column(String(100))
    facebook_page = Column(String(500))
    website = Column(String(500))

    # Verification
    is_verified = Column(Boolean, default=False)
    verified_at = Column(DateTime)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    impacts = relationship("ImpactMetric", back_populates="doer")

    def __repr__(self):
        return f"<Doer {self.name}>"


class ImpactMetric(Base):
    """Specific impact measurement for a doer"""
    __tablename__ = "impact_metrics"

    id = Column(Integer, primary_key=True, index=True)
    doer_id = Column(Integer, ForeignKey("doers.id"), nullable=False)

    # Impact Details
    title = Column(String(255), nullable=False)
    description = Column(Text)
    category = Column(Enum(ImpactCategory), nullable=False)

    # Measurement
    scale = Column(Float, default=0.0)  # People affected
    significance = Column(Float, default=0.0)  # Importance 0-100
    sustainability = Column(Float, default=0.0)  # Duration score 0-100
    speed = Column(Float, default=0.0)  # Delivery speed 0-100

    # Overall Score (calculated)
    impact_score = Column(Float, default=0.0)

    # Evidence
    evidence_urls = Column(JSON)
    source_news_events = Column(JSON)  # Related news event IDs

    # Timeline
    started_at = Column(DateTime)
    completed_at = Column(DateTime)

    # Verification
    is_verified = Column(Boolean, default=False)
    verified_by = Column(String(255))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    doer = relationship("Doer", back_populates="impacts")

    def __repr__(self):
        return f"<ImpactMetric {self.title}>"
