from core import scheduler

from datetime import datetime

MOSCOW_TZ = 'Europe/Moscow'


async def crone_plan(
    func,
    hour=None,
    minute=None,
    day=None,
    month=None,
    day_of_week=None,
    **kwargs
):
    return scheduler.add_job(
        func,
        trigger='cron',
        hour=hour,
        minute=minute,
        day=day,
        month=month,
        day_of_week=day_of_week,
        timezone=MOSCOW_TZ,
        **kwargs
    )


async def date_plan(
    func,
    time: datetime,
    **kwargs
):
    return scheduler.add_job(
        func,
        trigger='date',
        run_date=time,
        timezone=MOSCOW_TZ,
        **kwargs
    )


async def interval_plan(
    func,
    weeks=None,
    days=None,
    hours=None,
    minutes=None,
    seconds=None,
    **kwargs
):
    return scheduler.add_job(
        func,
        trigger='interval',
        weeks=weeks,
        days=days,
        hours=hours,
        minutes=minutes,
        seconds=seconds,
        **kwargs
    )
