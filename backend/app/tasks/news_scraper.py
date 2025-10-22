"""News scraping tasks"""

import asyncio
import hashlib
from datetime import datetime
from typing import List, Dict
import feedparser
import requests
from bs4 import BeautifulSoup

from app.tasks.celery_app import celery_app
from app.core.database import AsyncSessionLocal
from app.models.news import NewsSource, NewsEvent, NewsCategory
from sqlalchemy import select


@celery_app.task(name="app.tasks.news_scraper.scrape_all_sources")
def scrape_all_sources():
    """Scrape all enabled news sources"""
    asyncio.run(async_scrape_all_sources())


async def async_scrape_all_sources():
    """Async version of scrape all sources"""
    async with AsyncSessionLocal() as db:
        # Get all enabled sources with RSS feeds
        stmt = select(NewsSource).where(
            NewsSource.scraping_enabled == True,
            NewsSource.rss_feed.isnot(None)
        )
        result = await db.execute(stmt)
        sources = result.scalars().all()

        for source in sources:
            try:
                await scrape_source(source, db)
            except Exception as e:
                print(f"Error scraping {source.name}: {str(e)}")

        await db.commit()


async def scrape_source(source: NewsSource, db):
    """Scrape a single news source"""
    print(f"Scraping {source.name}...")

    try:
        # Parse RSS feed
        feed = feedparser.parse(source.rss_feed)

        for entry in feed.entries[:20]:  # Limit to 20 latest entries
            # Create content hash for deduplication
            content = entry.get("summary", entry.get("description", ""))
            content_hash = hashlib.sha256(content.encode()).hexdigest()

            # Check if article already exists
            stmt = select(NewsEvent).where(NewsEvent.content_hash == content_hash)
            result = await db.execute(stmt)
            existing = result.scalar_one_or_none()

            if existing:
                continue  # Skip duplicates

            # Extract published date
            published_at = None
            if hasattr(entry, "published_parsed"):
                published_at = datetime(*entry.published_parsed[:6])

            # Create new event
            new_event = NewsEvent(
                source_id=source.id,
                title=entry.get("title", "")[:500],
                content=content,
                summary=content[:500] if len(content) > 500 else content,
                url=entry.get("link", ""),
                category=categorize_news(entry.get("title", "")),
                content_hash=content_hash,
                published_at=published_at,
                trust_score=source.trust_score,  # Inherit from source
            )

            db.add(new_event)

        # Update last scraped time
        source.last_scraped_at = datetime.utcnow()
        source.total_articles = source.total_articles + len(feed.entries[:20])

    except Exception as e:
        print(f"Error parsing feed for {source.name}: {str(e)}")


def categorize_news(title: str) -> NewsCategory:
    """Simple categorization based on keywords"""
    title_lower = title.lower()

    keywords = {
        NewsCategory.POLITICS: ["सरकार", "government", "राजनीति", "politics", "minister", "parliament", "election"],
        NewsCategory.ECONOMY: ["अर्थ", "economy", "business", "bank", "नेप्से", "nepse", "stock", "trade"],
        NewsCategory.INFRASTRUCTURE: ["सडक", "road", "पुल", "bridge", "infrastructure", "construction"],
        NewsCategory.DISASTER: ["भूकम्प", "earthquake", "बाढी", "flood", "disaster", "landslide"],
        NewsCategory.MIGRATION: ["migration", "remittance", "manpower", "foreign employment"],
        NewsCategory.HEALTH: ["health", "hospital", "स्वास्थ्य", "covid", "disease"],
        NewsCategory.EDUCATION: ["education", "school", "शिक्षा", "university", "student"],
    }

    for category, terms in keywords.items():
        if any(term in title_lower for term in terms):
            return category

    return NewsCategory.OTHER


@celery_app.task(name="app.tasks.news_scraper.scrape_source_by_id")
def scrape_source_by_id(source_id: int):
    """Scrape a specific news source by ID"""
    asyncio.run(async_scrape_source_by_id(source_id))


async def async_scrape_source_by_id(source_id: int):
    """Async version of scrape source by ID"""
    async with AsyncSessionLocal() as db:
        stmt = select(NewsSource).where(NewsSource.id == source_id)
        result = await db.execute(stmt)
        source = result.scalar_one_or_none()

        if source:
            await scrape_source(source, db)
            await db.commit()
