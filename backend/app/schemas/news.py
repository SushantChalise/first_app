"""News schemas"""

from datetime import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel, HttpUrl

from app.models.news import NewsCategory


class NewsSourceCreate(BaseModel):
    """Schema for creating a news source"""
    name: str
    name_nepali: Optional[str] = None
    url: HttpUrl
    source_type: str
    region: str
    language: str = "nepali"
    description: Optional[str] = None
    rss_feed: Optional[str] = None


class NewsSourceResponse(BaseModel):
    """Schema for news source response"""
    id: int
    name: str
    url: str
    source_type: str
    region: str
    language: str
    trust_score: float
    total_articles: int
    created_at: datetime

    class Config:
        from_attributes = True


class NewsEventCreate(BaseModel):
    """Schema for creating a news event"""
    source_id: int
    title: str
    title_nepali: Optional[str] = None
    content: Optional[str] = None
    content_nepali: Optional[str] = None
    summary: Optional[str] = None
    url: Optional[str] = None
    image_url: Optional[str] = None
    category: NewsCategory = NewsCategory.OTHER
    district: Optional[str] = None
    province: Optional[str] = None
    published_at: Optional[datetime] = None


class NewsEventResponse(BaseModel):
    """Schema for news event response"""
    id: int
    source_id: int
    title: str
    summary: Optional[str]
    url: Optional[str]
    image_url: Optional[str]
    category: NewsCategory
    district: Optional[str]
    province: Optional[str]
    trust_score: float
    sentiment_score: float
    views: int
    published_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True


class NewsEventDetail(NewsEventResponse):
    """Schema for detailed news event"""
    content: Optional[str]
    entities: Optional[Dict]
    keywords: Optional[List[str]]
    verification_status: str
    source: NewsSourceResponse

    class Config:
        from_attributes = True
