"""Prediction market endpoints"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from sqlalchemy.orm import selectinload
from datetime import datetime

from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.prediction import Prediction, PredictionOutcome, PredictionVote, PredictionStatus
from app.schemas.prediction import (
    PredictionCreate,
    PredictionResponse,
    PredictionVoteCreate,
    PredictionVoteResponse,
)

router = APIRouter()


@router.post("/", response_model=PredictionResponse, status_code=status.HTTP_201_CREATED)
async def create_prediction(
    prediction_data: PredictionCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Create a new prediction"""

    # Create prediction
    new_prediction = Prediction(
        question=prediction_data.question,
        question_nepali=prediction_data.question_nepali,
        description=prediction_data.description,
        category=prediction_data.category,
        prediction_type=prediction_data.prediction_type,
        closes_at=prediction_data.closes_at,
        resolution_criteria=prediction_data.resolution_criteria,
        creator_id=user_id,
    )

    db.add(new_prediction)
    await db.flush()

    # Create outcomes
    for outcome_data in prediction_data.outcomes:
        outcome = PredictionOutcome(
            prediction_id=new_prediction.id,
            title=outcome_data.title,
            description=outcome_data.description,
            outcome_type=outcome_data.outcome_type,
        )
        db.add(outcome)

    await db.commit()
    await db.refresh(new_prediction)

    # Load outcomes
    stmt = select(Prediction).options(selectinload(Prediction.outcomes)).where(Prediction.id == new_prediction.id)
    result = await db.execute(stmt)
    prediction = result.scalar_one()

    return PredictionResponse.from_orm(prediction)


@router.get("/", response_model=List[PredictionResponse])
async def get_predictions(
    status: Optional[PredictionStatus] = None,
    category: Optional[str] = None,
    limit: int = Query(20, le=100),
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """Get predictions with filters"""

    stmt = select(Prediction).options(selectinload(Prediction.outcomes))

    if status:
        stmt = stmt.where(Prediction.status == status)
    else:
        # Default to active predictions
        stmt = stmt.where(Prediction.status == PredictionStatus.ACTIVE)

    if category:
        stmt = stmt.where(Prediction.category == category)

    stmt = stmt.order_by(desc(Prediction.created_at)).limit(limit).offset(offset)

    result = await db.execute(stmt)
    predictions = result.scalars().all()

    return [PredictionResponse.from_orm(pred) for pred in predictions]


@router.get("/{prediction_id}", response_model=PredictionResponse)
async def get_prediction(prediction_id: int, db: AsyncSession = Depends(get_db)):
    """Get detailed prediction"""

    stmt = select(Prediction).options(selectinload(Prediction.outcomes)).where(Prediction.id == prediction_id)
    result = await db.execute(stmt)
    prediction = result.scalar_one_or_none()

    if not prediction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Prediction not found"
        )

    # Increment view count
    prediction.view_count += 1
    await db.commit()

    return PredictionResponse.from_orm(prediction)


@router.post("/{prediction_id}/vote", response_model=PredictionVoteResponse)
async def vote_on_prediction(
    prediction_id: int,
    vote_data: PredictionVoteCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Vote on a prediction outcome"""

    # Check if prediction exists and is active
    stmt = select(Prediction).where(Prediction.id == prediction_id)
    result = await db.execute(stmt)
    prediction = result.scalar_one_or_none()

    if not prediction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Prediction not found"
        )

    if prediction.status != PredictionStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Prediction is not active"
        )

    if prediction.closes_at < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Prediction has closed"
        )

    # Check if outcome exists
    stmt = select(PredictionOutcome).where(PredictionOutcome.id == vote_data.outcome_id)
    result = await db.execute(stmt)
    outcome = result.scalar_one_or_none()

    if not outcome or outcome.prediction_id != prediction_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Outcome not found"
        )

    # Check if user already voted
    stmt = select(PredictionVote).where(
        PredictionVote.prediction_id == prediction_id,
        PredictionVote.user_id == user_id
    )
    result = await db.execute(stmt)
    existing_vote = result.scalar_one_or_none()

    if existing_vote:
        # Update existing vote
        existing_vote.outcome_id = vote_data.outcome_id
        existing_vote.confidence = vote_data.confidence
        existing_vote.reasoning = vote_data.reasoning
        vote = existing_vote
    else:
        # Create new vote
        vote = PredictionVote(
            prediction_id=prediction_id,
            outcome_id=vote_data.outcome_id,
            user_id=user_id,
            confidence=vote_data.confidence,
            reasoning=vote_data.reasoning,
        )
        db.add(vote)

        # Update prediction stats
        prediction.total_votes += 1

    # Update outcome stats
    outcome.total_votes += 1

    await db.commit()
    await db.refresh(vote)

    return PredictionVoteResponse.from_orm(vote)
