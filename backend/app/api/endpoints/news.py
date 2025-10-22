"""News aggregation endpoints"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from sqlalchemy.orm import selectinload

from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.news import NewsEvent, NewsSource, NewsCategory
from app.schemas.news import (
    NewsEventResponse,
    NewsEventDetail,
    NewsSourceResponse,
)

router = APIRouter()


@router.get("/events", response_model=List[NewsEventResponse])
async def get_news_events(
    category: Optional[NewsCategory] = None,
    district: Optional[str] = None,
    limit: int = Query(50, le=100),
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """Get news events with filters"""

    stmt = select(NewsEvent).order_by(desc(NewsEvent.published_at))

    if category:
        stmt = stmt.where(NewsEvent.category == category)

    if district:
        stmt = stmt.where(NewsEvent.district == district)

    stmt = stmt.limit(limit).offset(offset)

    result = await db.execute(stmt)
    events = result.scalars().all()

    return [NewsEventResponse.from_orm(event) for event in events]


@router.get("/events/{event_id}", response_model=NewsEventDetail)
async def get_news_event(event_id: int, db: AsyncSession = Depends(get_db)):
    """Get detailed news event"""

    stmt = select(NewsEvent).options(selectinload(NewsEvent.source)).where(NewsEvent.id == event_id)
    result = await db.execute(stmt)
    event = result.scalar_one_or_none()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="News event not found"
        )

    # Increment view count
    event.views += 1
    await db.commit()

    return NewsEventDetail.from_orm(event)


@router.get("/sources", response_model=List[NewsSourceResponse])
async def get_news_sources(
    region: Optional[str] = None,
    source_type: Optional[str] = None,
    limit: int = Query(50, le=100),
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """Get news sources with filters"""

    stmt = select(NewsSource).order_by(desc(NewsSource.trust_score))

    if region:
        stmt = stmt.where(NewsSource.region == region)

    if source_type:
        stmt = stmt.where(NewsSource.source_type == source_type)

    stmt = stmt.limit(limit).offset(offset)

    result = await db.execute(stmt)
    sources = result.scalars().all()

    return [NewsSourceResponse.from_orm(source) for source in sources]


@router.get("/categories", response_model=List[dict])
async def get_categories():
    """Get available news categories"""
    return [
        {"value": cat.value, "label": cat.value.replace("_", " ").title()}
        for cat in NewsCategory
    ]


@router.get("/trending", response_model=List[NewsEventResponse])
async def get_trending_news(
    limit: int = Query(10, le=50),
    db: AsyncSession = Depends(get_db)
):
    """Get trending news based on views and recency"""

    # Simple trending algorithm: most views in last 24 hours
    from datetime import datetime, timedelta
    yesterday = datetime.utcnow() - timedelta(days=1)

    stmt = (
        select(NewsEvent)
        .where(NewsEvent.created_at >= yesterday)
        .order_by(desc(NewsEvent.views))
        .limit(limit)
    )

    result = await db.execute(stmt)
    events = result.scalars().all()

    return [NewsEventResponse.from_orm(event) for event in events]
