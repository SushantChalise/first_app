"""Celery application configuration"""

from celery import Celery
from celery.schedules import crontab
from app.core.config import settings

# Create Celery app
celery_app = Celery(
    "nepal_intelligence",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=[
        "app.tasks.news_scraper",
        "app.tasks.trust_scorer",
        "app.tasks.analytics",
    ]
)

# Configure Celery
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kathmandu",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
    task_soft_time_limit=25 * 60,  # 25 minutes
)

# Periodic tasks schedule
celery_app.conf.beat_schedule = {
    "scrape-news-every-5-minutes": {
        "task": "app.tasks.news_scraper.scrape_all_sources",
        "schedule": crontab(minute="*/5"),  # Every 5 minutes
    },
    "update-trust-scores-hourly": {
        "task": "app.tasks.trust_scorer.update_all_trust_scores",
        "schedule": crontab(minute=0),  # Every hour
    },
    "close-expired-polls": {
        "task": "app.tasks.analytics.close_expired_polls",
        "schedule": crontab(minute="*/10"),  # Every 10 minutes
    },
    "close-expired-predictions": {
        "task": "app.tasks.analytics.close_expired_predictions",
        "schedule": crontab(minute="*/10"),  # Every 10 minutes
    },
}
