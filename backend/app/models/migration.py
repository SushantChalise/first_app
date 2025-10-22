"""Migration intelligence models"""

import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Enum, JSON, Date
from sqlalchemy.orm import relationship

from app.core.database import Base


class MigrationCategory(str, enum.Enum):
    """Migration worker category"""
    UNSKILLED = "unskilled"  # Laborers, cleaners
    SEMI_SKILLED = "semi_skilled"  # Drivers, operators
    SKILLED = "skilled"  # Electricians, plumbers
    PROFESSIONAL = "professional"  # Engineers, nurses
    HIGHLY_SKILLED = "highly_skilled"  # Doctors, specialists
    STUDENT = "student"


class MigrationType(str, enum.Enum):
    """Type of migration"""
    LABOR = "labor"
    STUDENT = "student"
    DEPENDENT = "dependent"
    PERMANENT = "permanent"
    TEMPORARY = "temporary"


class MigrationFlow(Base):
    """Daily migration flow tracking"""
    __tablename__ = "migration_flows"

    id = Column(Integer, primary_key=True, index=True)

    # Date of migration
    flow_date = Column(Date, nullable=False, index=True)

    # Destination
    destination_country = Column(String(100), nullable=False)
    destination_city = Column(String(100))

    # Origin
    origin_district = Column(String(100), nullable=False)
    origin_municipality = Column(String(100))

    # Worker Details
    category = Column(Enum(MigrationCategory), nullable=False)
    migration_type = Column(Enum(MigrationType), nullable=False)
    skill_level = Column(String(100))
    occupation = Column(String(100))

    # Demographics
    gender = Column(String(20))
    age_group = Column(String(20))  # 18-25, 26-35, etc.
    education_level = Column(String(50))

    # Statistics
    count = Column(Integer, default=1)  # Number of people in this flow
    avg_salary = Column(Float)  # Expected monthly salary
    recruitment_agency = Column(String(255))

    # Data Source
    source = Column(String(100))  # labor_permit, noc, embassy, etc.
    permit_number = Column(String(100))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<MigrationFlow {self.origin_district} -> {self.destination_country}>"


class DistrictMigration(Base):
    """Aggregated migration statistics by district"""
    __tablename__ = "district_migration"

    id = Column(Integer, primary_key=True, index=True)

    # Location
    district = Column(String(100), nullable=False, index=True)
    province = Column(String(100))

    # Time Period
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)

    # Current Status
    total_abroad = Column(Integer, default=0)  # Estimated current migrants
    monthly_departures = Column(Integer, default=0)
    monthly_returns = Column(Integer, default=0)
    net_migration = Column(Integer, default=0)

    # Financial
    monthly_remittance = Column(Float, default=0.0)  # In NPR
    per_capita_remittance = Column(Float, default=0.0)

    # Demographics
    male_migrants = Column(Integer, default=0)
    female_migrants = Column(Integer, default=0)
    youth_migrants = Column(Integer, default=0)  # Under 30

    # Skill Composition
    unskilled_count = Column(Integer, default=0)
    semi_skilled_count = Column(Integer, default=0)
    skilled_count = Column(Integer, default=0)
    professional_count = Column(Integer, default=0)
    student_count = Column(Integer, default=0)

    # Top Destinations
    top_destinations = Column(JSON)  # [{country, count, percentage}]

    # Social Impact Indicators
    household_migration_rate = Column(Float, default=0.0)  # Percentage
    gender_ratio = Column(Float, default=0.0)  # Male to female ratio
    labor_availability = Column(Float, default=100.0)  # 0-100 index
    school_enrollment_change = Column(Float, default=0.0)  # Percentage change
    elderly_care_crisis_index = Column(Float, default=0.0)  # 0-100

    # Economic Impact
    agriculture_labor_shortage = Column(Float, default=0.0)  # 0-100
    construction_activity_index = Column(Float, default=100.0)  # 0-200
    local_business_revenue_change = Column(Float, default=0.0)  # Percentage

    # Predictions
    next_3_month_forecast = Column(JSON)  # Predicted departures
    brain_drain_index = Column(Float, default=0.0)  # 0-100

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<DistrictMigration {self.district} {self.year}-{self.month:02d}>"
