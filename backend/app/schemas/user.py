"""User schemas"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

from app.models.user import UserRole, UserTier


class UserCreate(BaseModel):
    """Schema for creating a new user"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8)
    full_name: Optional[str] = None
    country: Optional[str] = None
    hometown: Optional[str] = None
    district: Optional[str] = None
    timezone: str = "Asia/Kathmandu"
    is_diaspora: bool = False


class UserLogin(BaseModel):
    """Schema for user login"""
    username: str
    password: str


class UserUpdate(BaseModel):
    """Schema for updating user profile"""
    full_name: Optional[str] = None
    phone: Optional[str] = None
    bio: Optional[str] = None
    country: Optional[str] = None
    hometown: Optional[str] = None
    district: Optional[str] = None
    timezone: Optional[str] = None


class UserResponse(BaseModel):
    """Schema for user response"""
    id: int
    email: str
    username: str
    full_name: Optional[str]
    country: Optional[str]
    hometown: Optional[str]
    district: Optional[str]
    timezone: str
    role: UserRole
    tier: UserTier
    is_diaspora: bool
    is_verified: bool
    trust_score: float
    prediction_accuracy: float
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    """Schema for authentication token"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserResponse
