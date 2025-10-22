"""Trust scoring models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship

from app.core.database import Base


class TrustFactor(str, enum.Enum):
    """Trust factor types"""
    HISTORICAL_ACCURACY = "historical_accuracy"
    TRANSPARENCY = "transparency"
    INDEPENDENCE = "independence"
    COMMUNITY_VALIDATION = "community_validation"
    EXPERT_VALIDATION = "expert_validation"
    SOURCE_CREDIBILITY = "source_credibility"
    CONSISTENCY = "consistency"
    TECHNICAL_AUTH = "technical_authentication"


class TrustScore(Base):
    """Trust score tracking for any entity (source, user, content)"""
    __tablename__ = "trust_scores"

    id = Column(Integer, primary_key=True, index=True)

    # Entity Reference (polymorphic)
    entity_type = Column(String(50), nullable=False)  # source, user, news_event, prediction
    entity_id = Column(Integer, nullable=False)

    # Score Components
    overall_score = Column(Float, default=50.0)  # 0-100
    historical_accuracy = Column(Float, default=50.0)  # 40% weight
    transparency = Column(Float, default=50.0)  # 20% weight
    independence = Column(Float, default=50.0)  # 20% weight
    community_validation = Column(Float, default=50.0)  # 20% weight

    # Tracking
    previous_score = Column(Float)
    score_change = Column(Float, default=0.0)
    total_evaluations = Column(Integer, default=0)
    last_evaluated_at = Column(DateTime)

    # Evidence
    evidence = Column(Text)  # Why this score?
    calculation_details = Column(Text)  # JSON string of calculation breakdown

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<TrustScore {self.entity_type}:{self.entity_id} = {self.overall_score}>"
