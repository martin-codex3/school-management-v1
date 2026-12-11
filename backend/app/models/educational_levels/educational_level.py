import uuid
from datetime import UTC, datetime

from sqlalchemy import DateTime, String, func, select
from sqlalchemy.orm import relationship

from app.utils.base import Base


class EducationalLevel(Base):
    __tablename__ = "educational_levels"
