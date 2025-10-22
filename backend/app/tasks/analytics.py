"""Analytics and maintenance tasks"""

import asyncio
from datetime import datetime
from sqlalchemy import select

from app.tasks.celery_app import celery_app
from app.core.database import AsyncSessionLocal
from app.models.sentiment import Poll, PollStatus
from app.models.prediction import Prediction, PredictionStatus


@celery_app.task(name="app.tasks.analytics.close_expired_polls")
def close_expired_polls():
    """Close polls that have reached their end time"""
    asyncio.run(async_close_expired_polls())


async def async_close_expired_polls():
    """Async version of close expired polls"""
    async with AsyncSessionLocal() as db:
        now = datetime.utcnow()

        stmt = select(Poll).where(
            Poll.status == PollStatus.ACTIVE,
            Poll.closes_at <= now
        )
        result = await db.execute(stmt)
        expired_polls = result.scalars().all()

        for poll in expired_polls:
            poll.status = PollStatus.CLOSED

        await db.commit()
        print(f"Closed {len(expired_polls)} expired polls")


@celery_app.task(name="app.tasks.analytics.close_expired_predictions")
def close_expired_predictions():
    """Close predictions that have reached their end time"""
    asyncio.run(async_close_expired_predictions())


async def async_close_expired_predictions():
    """Async version of close expired predictions"""
    async with AsyncSessionLocal() as db:
        now = datetime.utcnow()

        stmt = select(Prediction).where(
            Prediction.status == PredictionStatus.ACTIVE,
            Prediction.closes_at <= now
        )
        result = await db.execute(stmt)
        expired_predictions = result.scalars().all()

        for prediction in expired_predictions:
            prediction.status = PredictionStatus.CLOSED

        await db.commit()
        print(f"Closed {len(expired_predictions)} expired predictions")
