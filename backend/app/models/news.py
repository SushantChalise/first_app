"""News aggregation models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, ForeignKey, JSON, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ARRAY

from app.core.database import Base


class NewsCategory(str, enum.Enum):
    """News category enumeration"""
    POLITICS = "politics"
    ECONOMY = "economy"
    INFRASTRUCTURE = "infrastructure"
    SOCIAL = "social"
    DISASTER = "disaster"
    MIGRATION = "migration"
    INTERNATIONAL = "international"
    TECHNOLOGY = "technology"
    HEALTH = "health"
    EDUCATION = "education"
    ENVIRONMENT = "environment"
    SPORTS = "sports"
    ENTERTAINMENT = "entertainment"
    OTHER = "other"


class NewsSource(Base):
    """News source model - tracks all media outlets"""
    __tablename__ = "news_sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    name_nepali = Column(String(255))
    url = Column(String(500), unique=True, nullable=False)

    # Source Classification
    source_type = Column(String(50))  # newspaper, digital, tv, radio, youtube
    region = Column(String(100))  # domestic, diaspora_usa, diaspora_uk, etc.
    language = Column(String(50), default="nepali")

    # Trust & Quality
    trust_score = Column(Float, default=50.0)  # 0-100
    historical_accuracy = Column(Float, default=0.0)
    transparency_score = Column(Float, default=50.0)
    independence_score = Column(Float, default=50.0)

    # Metadata
    description = Column(Text)
    established_year = Column(Integer)
    owner = Column(String(255))
    political_leaning = Column(String(50))  # left, center, right, neutral

    # Scraping Configuration
    rss_feed = Column(String(500))
    scraping_enabled = Column(Boolean, default=True)
    scraping_config = Column(JSON)  # Selectors, patterns, etc.
    last_scraped_at = Column(DateTime)

    # Statistics
    total_articles = Column(Integer, default=0)
    avg_accuracy = Column(Float, default=0.0)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    events = relationship("NewsEvent", back_populates="source")

    def __repr__(self):
        return f"<NewsSource {self.name}>"


class NewsEvent(Base):
    """News event model - individual news items"""
    __tablename__ = "news_events"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("news_sources.id"), nullable=False)

    # Content
    title = Column(String(500), nullable=False)
    title_nepali = Column(String(500))
    content = Column(Text)
    content_nepali = Column(Text)
    summary = Column(Text)
    url = Column(String(1000))
    image_url = Column(String(1000))

    # Classification
    category = Column(Enum(NewsCategory), default=NewsCategory.OTHER)
    subcategory = Column(String(100))

    # Location
    district = Column(String(100))
    province = Column(String(100))
    municipality = Column(String(100))
    coordinates = Column(JSON)  # {lat, lng}

    # Entities & Analysis
    entities = Column(JSON)  # People, organizations, locations extracted
    keywords = Column(ARRAY(String))
    sentiment_score = Column(Float, default=0.0)  # -1 to 1

    # Trust & Verification
    trust_score = Column(Float, default=50.0)  # 0-100
    verification_status = Column(String(50), default="unverified")  # unverified, verified, disputed
    verified_by = Column(String(255))

    # Engagement
    views = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    reactions = Column(JSON)  # {type: count}

    # Metadata
    author = Column(String(255))
    published_at = Column(DateTime)
    scraped_at = Column(DateTime, default=datetime.utcnow)

    # Deduplication
    content_hash = Column(String(64), index=True)  # For duplicate detection
    cluster_id = Column(String(100))  # Events about same story

    # Historical Threading
    thread_id = Column(Integer, ForeignKey("historical_threads.id"))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    source = relationship("NewsSource", back_populates="events")
    thread = relationship("HistoricalThread", back_populates="events")

    def __repr__(self):
        return f"<NewsEvent {self.title[:50]}>"
