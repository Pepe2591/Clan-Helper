from enum import Enum


class DefaultClanRoles(dict, Enum):

    LEADER = {
        'id': 1,
        'name': '👑 Лидер',
        'description': 'Основатель клана. Обладает всеми полномочиями.'
    },

    MARSHAL = {
        'id': 2,
        'name': '🔱 Маршал',
        'description': 'Заместитель лидера. Помогает в управлении кланом.'
    },

    MAJOR_STRATEGIST = {
        'id': 3,
        'name': '🗡 Стратег Майор',
        'description': 'Военный советник клана.'
    },

    TREASURER_MAJOR = {
        'id': 4,
        'name': '🔑 Казначей Майор',
        'description': 'Отвечает за финансовую сторону клана. 2 в клане.'
    },

    MAJOR = {
        'id': 5,
        'name': '🎖 Майор',
        'description': 'Один из старейших участников клана.'
    },

    CAPTAIN = {
        'id': 6,
        'name': '🏅 Капитан',
        'description': 'Старший участник клана. Выше по званию Рядового.'
    },

    ORDINARY = {
        'id': 7,
        'name': '🎩 Рядовой',
        'description': 'Новичок клана'
    },



class Status(str, Enum):
    KICKED = 'kicked'
    MUTED = 'muted'
    LEFT = 'left'


class DungeonStatus(str, Enum):
    OPEN = "open"
    FULL = "full"
    STARTED = "started"
    FINISHED = "finished"
    CANCELLED = "cancelled"


class RentStatus(str, Enum):
    ACTIVE = "active"
    TAKEN = "taken"
    RETURNED = "returned"
    CLOSED = "closed"
