"""Trust scoring tasks"""

import asyncio
from datetime import datetime
from sqlalchemy import select

from app.tasks.celery_app import celery_app
from app.core.database import AsyncSessionLocal
from app.models.news import NewsSource
from app.models.user import User


@celery_app.task(name="app.tasks.trust_scorer.update_all_trust_scores")
def update_all_trust_scores():
    """Update trust scores for all entities"""
    asyncio.run(async_update_all_trust_scores())


async def async_update_all_trust_scores():
    """Async version of update trust scores"""
    async with AsyncSessionLocal() as db:
        # Update news source trust scores
        stmt = select(NewsSource)
        result = await db.execute(stmt)
        sources = result.scalars().all()

        for source in sources:
            # Simple trust calculation based on historical accuracy
            # In production, this would be much more sophisticated
            if source.total_articles > 0:
                trust_components = [
                    source.historical_accuracy * 0.4,
                    source.transparency_score * 0.2,
                    source.independence_score * 0.2,
                    50.0 * 0.2,  # Community validation placeholder
                ]
                source.trust_score = sum(trust_components)

        await db.commit()


@celery_app.task(name="app.tasks.trust_scorer.calculate_user_trust")
def calculate_user_trust(user_id: int):
    """Calculate trust score for a specific user"""
    asyncio.run(async_calculate_user_trust(user_id))


async def async_calculate_user_trust(user_id: int):
    """Async version of calculate user trust"""
    async with AsyncSessionLocal() as db:
        stmt = select(User).where(User.id == user_id)
        result = await db.execute(stmt)
        user = result.scalar_one_or_none()

        if user:
            # Calculate prediction accuracy
            if user.total_predictions > 0:
                user.prediction_accuracy = (user.correct_predictions / user.total_predictions) * 100

                # Trust score based on prediction accuracy
                # Starts at 50, increases with accuracy
                accuracy_bonus = (user.prediction_accuracy - 50) * 0.5
                user.trust_score = max(0, min(100, 50 + accuracy_bonus))

            await db.commit()
