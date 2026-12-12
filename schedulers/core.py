import os

from apscheduler.executors.pool import ThreadPoolExecutor
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(), override=True)

jobstores = {
    'default' : SQLAlchemyJobStore(os.getenv('SQLALHEMY_URL'))
}

executors = {
    'default' : ThreadPoolExecutor(max_workers=20)
}

job_defaults = {
    'coalesce' : True,
    'max_instances' : 10,
}

scheduler = AsyncIOScheduler(
    jobstores=jobstores,
    executors=executors,
    job_defaults=job_defaults,
    timezone='Europe/Moscow'
)