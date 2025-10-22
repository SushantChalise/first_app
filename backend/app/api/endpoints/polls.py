"""Polling and sentiment endpoints"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from sqlalchemy.orm import selectinload
from datetime import datetime

from app.core.database import get_db
from app.core.security import get_current_user_id
from app.models.sentiment import Poll, PollOption, PollVote, PollStatus, PollType
from app.schemas.sentiment import (
    PollCreate,
    PollResponse,
    PollVoteCreate,
    PollVoteResponse,
)

router = APIRouter()


@router.post("/", response_model=PollResponse, status_code=status.HTTP_201_CREATED)
async def create_poll(
    poll_data: PollCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Create a new poll"""

    # Create poll
    new_poll = Poll(
        question=poll_data.question,
        question_nepali=poll_data.question_nepali,
        description=poll_data.description,
        context=poll_data.context,
        poll_type=poll_data.poll_type,
        closes_at=poll_data.closes_at,
        category=poll_data.category,
        target_audience=poll_data.target_audience,
        created_by=user_id,
    )

    db.add(new_poll)
    await db.flush()

    # Create options
    for option_data in poll_data.options:
        option = PollOption(
            poll_id=new_poll.id,
            text=option_data.text,
            text_nepali=option_data.text_nepali,
            description=option_data.description,
            order=option_data.order,
        )
        db.add(option)

    await db.commit()
    await db.refresh(new_poll)

    # Load options
    stmt = select(Poll).options(selectinload(Poll.options)).where(Poll.id == new_poll.id)
    result = await db.execute(stmt)
    poll = result.scalar_one()

    return PollResponse.from_orm(poll)


@router.get("/", response_model=List[PollResponse])
async def get_polls(
    poll_type: Optional[PollType] = None,
    status: Optional[PollStatus] = None,
    category: Optional[str] = None,
    limit: int = Query(20, le=100),
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """Get polls with filters"""

    stmt = select(Poll).options(selectinload(Poll.options))

    if poll_type:
        stmt = stmt.where(Poll.poll_type == poll_type)

    if status:
        stmt = stmt.where(Poll.status == status)
    else:
        # Default to active polls
        stmt = stmt.where(Poll.status == PollStatus.ACTIVE)

    if category:
        stmt = stmt.where(Poll.category == category)

    stmt = stmt.order_by(desc(Poll.created_at)).limit(limit).offset(offset)

    result = await db.execute(stmt)
    polls = result.scalars().all()

    return [PollResponse.from_orm(poll) for poll in polls]


@router.get("/{poll_id}", response_model=PollResponse)
async def get_poll(poll_id: int, db: AsyncSession = Depends(get_db)):
    """Get detailed poll"""

    stmt = select(Poll).options(selectinload(Poll.options)).where(Poll.id == poll_id)
    result = await db.execute(stmt)
    poll = result.scalar_one_or_none()

    if not poll:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Poll not found"
        )

    # Increment view count
    poll.view_count += 1
    await db.commit()

    return PollResponse.from_orm(poll)


@router.post("/{poll_id}/vote", response_model=PollVoteResponse)
async def vote_on_poll(
    poll_id: int,
    vote_data: PollVoteCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Vote on a poll"""

    # Check if poll exists and is active
    stmt = select(Poll).where(Poll.id == poll_id)
    result = await db.execute(stmt)
    poll = result.scalar_one_or_none()

    if not poll:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Poll not found"
        )

    if poll.status != PollStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Poll is not active"
        )

    if poll.closes_at < datetime.utcnow():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Poll has closed"
        )

    # Check if option exists
    stmt = select(PollOption).where(PollOption.id == vote_data.option_id)
    result = await db.execute(stmt)
    option = result.scalar_one_or_none()

    if not option or option.poll_id != poll_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Poll option not found"
        )

    # Check if user already voted
    stmt = select(PollVote).where(
        PollVote.poll_id == poll_id,
        PollVote.user_id == user_id
    )
    result = await db.execute(stmt)
    existing_vote = result.scalar_one_or_none()

    if existing_vote:
        # Update existing vote
        # First, decrement old option count
        old_option_stmt = select(PollOption).where(PollOption.id == existing_vote.option_id)
        old_option_result = await db.execute(old_option_stmt)
        old_option = old_option_result.scalar_one()
        old_option.vote_count -= 1

        existing_vote.option_id = vote_data.option_id
        existing_vote.confidence = vote_data.confidence
        existing_vote.comment = vote_data.comment
        vote = existing_vote
    else:
        # Create new vote
        # Get user info for demographics
        from app.models.user import User
        user_stmt = select(User).where(User.id == user_id)
        user_result = await db.execute(user_stmt)
        user = user_result.scalar_one()

        vote = PollVote(
            poll_id=poll_id,
            option_id=vote_data.option_id,
            user_id=user_id,
            confidence=vote_data.confidence,
            comment=vote_data.comment,
            user_country=user.country,
            user_district=user.district,
            user_is_diaspora=user.is_diaspora,
        )
        db.add(vote)

        # Update poll stats
        poll.total_votes += 1
        poll.unique_voters += 1

    # Update option stats
    option.vote_count += 1

    # Recalculate percentages
    total_votes = poll.total_votes
    if total_votes > 0:
        # Update all option percentages
        options_stmt = select(PollOption).where(PollOption.poll_id == poll_id)
        options_result = await db.execute(options_stmt)
        all_options = options_result.scalars().all()

        for opt in all_options:
            opt.vote_percentage = (opt.vote_count / total_votes) * 100

    await db.commit()
    await db.refresh(vote)

    return PollVoteResponse.from_orm(vote)
