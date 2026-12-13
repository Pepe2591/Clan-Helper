from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from models.base import Base


class Event(Base):
    pass


class EventRegistration(Base):
    pass