from sqlalchemy import Column, Integer, String, DateTime, Boolean
from app.db.base import Base


class CalendarEvent(Base):
    __tablename__ = "calendar_events"

    id = Column(Integer, primary_key=True, index=True)

    google_event_id = Column(String, unique=True, index=True, nullable=False)
    summary = Column(String, nullable=True)

    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)

    # Intelligence fields
    is_duplicate = Column(Boolean, default=False)
    is_spam = Column(Boolean, default=False)
    cognitive_weight = Column(Integer, default=1)
