from __future__ import annotations

from sqlalchemy import String, BigInteger, ForeignKey, SmallInteger, UniqueConstraint
from sqlalchemy.orm import mapped_column, Mapped, relationship

from models.base import Base

class User(Base):
    __tablename__ = "users"

    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str | None] = mapped_column(String(50), nullable=True)

    username: Mapped[str | None] = mapped_column(String(32), index=True)
    tg_id: Mapped[int] = mapped_column(BigInteger, nullable=False, unique=True)

    profile: Mapped['Profile | None'] = relationship(back_populates="user")

    __table_args__ = (UniqueConstraint('username', 'tg_id', name='username_tg_id'),)

    def __repr__(self) -> str:
        return f"{self.first_name}, {self.last_name}"


class Profile(Base):
    __tablename__ = "profiles"

    nickname: Mapped[str] = mapped_column(String(30))

    user: Mapped['User'] = relationship(back_populates="profile")
    member: Mapped['Member | None'] = relationship(back_populates="profile")
    admin_role: Mapped['Admin| None'] = relationship(back_populates="profiles")

    user_fk: Mapped[int] = mapped_column(ForeignKey("users.id"), unique=True)

    admin_role_fk: Mapped[int | None] = mapped_column(
        ForeignKey("admin_roles.id"),   nullable=True
    )


class Admin(Base):
    """Глобальные админ-роли (не привязаны к клану)."""
    __tablename__ = "admin_roles"

    name: Mapped[str] = mapped_column(String(30), unique=True)
    level_access: Mapped[int] = mapped_column(SmallInteger, unique=True)
    description: Mapped[str] = mapped_column(String(255))

    profiles: Mapped[list['Profile']] = relationship(back_populates="admin_role")

    def __repr__(self) -> str:
        return f"{self.name=}, {self.level_access=}, {self.description=}"


class Member(Base):
    __tablename__ = "members"

    is_banned: Mapped[bool] = mapped_column(default=False, server_default=expression.false())
    is_muted: Mapped[bool] = mapped_column(default=False, server_default=expression.false())

    profile: Mapped['Profile'] = relationship(back_populates="member")
    clan: Mapped['Clan'] = relationship(back_populates="members")
    role: Mapped['Role'] = relationship(back_populates="member")

    dungeons: Mapped[list['Dungeon']] = relationship(back_populates="owner")
    saved_messages: Mapped[list['SavedMessage']] = relationship(back_populates='member')

    profile_fk: Mapped[int] = mapped_column(ForeignKey("profiles.id"), unique=True)
    clan_fk: Mapped[int] = mapped_column(ForeignKey("clans.id"))
    role_fk: Mapped[int] = mapped_column(ForeignKey('roles.id'))

    def __repr__(self) -> str:
        return f"{self.id=}, {self.profile_fk=}, {self.is_banned=}, {self.is_muted=}"

    

