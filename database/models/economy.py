from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship, MappedColumn

from models.base import Base


class Category(Base):
    __tablename__ = 'categories'
    name : Mapped[str] = relationship(String, primary_key=True)

class Item(Base):
    name : Mapped[str] = relationship(String, )