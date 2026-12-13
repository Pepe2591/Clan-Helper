from typing import

from sqlalchemy import ForeignKey, String, SmallInteger
from sqlalchemy.orm import mapped_column, Mapped, relationship

from base import Base   

class Clan(Base):
    __tablename__ = "clans"

    name: Mapped[str] = mapped_column(String(30))
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)

    tg_group_id: Mapped[str | None] = mapped_column(String(20), unique=True, nullable=True)

    roles: Mapped[list['Role']] = relationship(back_populates="clan")
    members: Mapped[list['Member']] = relationship(back_populates="clan")
    threads: Mapped[list['Thread']] = relationship(back_populates="clan")
    articles : Mapped[list['Article']] = relationship(back_populates="clan")
    applications : Mapped[list['Application']] = relationship(back_populates="clan")
    help_message : Mapped['HelpMessage'] = relationship(back_populates='clan')

    owner_fk: Mapped[int] = mapped_column(ForeignKey("profiles.id"))

    def __repr__(self) -> str:
        return f"{self.id=}, {self.name=}, {self.description=}, {self.tg_group_id=}, {self.owner_fk=}"


class Role(Base):
    __tablename__ = "roles"

    name: Mapped[str] = mapped_column(String(30))
    level_access: Mapped[int] = mapped_column(SmallInteger)
    description: Mapped[str] = mapped_column(String(255))

    member: Mapped[list['Member']] = relationship(back_populates="role")
    clan: Mapped['Clan'] = relationship(back_populates='roles')

    clan_fk: Mapped[int] = mapped_column(ForeignKey("clans.id"))

    def __repr__(self) -> str:
        return f"{self.name=}, {self.level_access=}, {self.description=}"


class Thread(Base):
    __tablename__ = "threads"

    image: Mapped[str] = mapped_column()
    title: Mapped[str] = mapped_column(String(50))
    lvl: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)

    clan: Mapped['Clan'] = relationship(back_populates="threads")

    clan_id: Mapped[int] = mapped_column(ForeignKey("clans.id"))

    def __repr__(self) -> str:
        return f"{self.title=}, {self.lvl=}, {self.clan_id=}"


class Article(Base):
    __tablename__ = "articles"


    image : Mapped[str | None] = mapped_column(String(150), nullable=True)
    title : Mapped[str | None] = mapped_column(String(100))
    text : Mapped[str] = mapped_column()

    clan : Mapped['Clan'] = relationship(back_populates='articles')
    clan_fk : Mapped[int] = mapped_column(ForeignKey('clans.id'))

    def __repr__(self) -> str:
        return f"{self.title=}, {self.text=}, {self.clan_fk=}"


class Application(Base):
    __tablename__ = "applications"

    profile : Mapped['Profile'] = relationship(back_populates="applications")
    clan : Mapped['Clan'] = relationship(back_populates='applications')

    profile_fk : Mapped[int] = mapped_column(ForeignKey("profiles.id"), unique=True)
    clan_fk : Mapped[int] = mapped_column(ForeignKey('clans.id'), unique=True)


class Category(Base):
    __tablename__ = "categories"

    name: Mapped[str] = mapped_column(String(30))


class HelpMessage(Base):
    __tablename__ = "help_messages"

    image : Mapped[str] = mapped_column(String(150))
    text : Mapped[str] = mapped_column()

    clan_fk : Mapped[int] = mapped_column(ForeignKey("clans.id"))
    clan : Mapped['Clan'] = relationship(back_populates="help_message")