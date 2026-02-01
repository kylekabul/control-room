from sqlalchemy import Column, Integer, String, DateTime
from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)

    google_refresh_token = Column(String, nullable=True)
    google_token_updated_at = Column(DateTime, nullable=True)
