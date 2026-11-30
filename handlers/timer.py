from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
import datetime

tabletop = SQLAlchemyJobStore(url='sqlite:///jobs.db')
scheduler = AsyncIOScheduler(jobstores={'default': tabletop},
                             job_defaults={
                             'coalesce': True,
                             'max_instances': 1,
                             'misfire_grace_time': 300})




"""
пример работы
-

scheduler.add_job(     # Функция (не вызывай её, просто передай имя)
    trigger='cron',         # Тип триггера
    hour=18,                # Параметры триггера
    minute=0,
    id='daily_summary',     # Уникальный ID — ОБЯЗАТЕЛЬНО для управления
    replace_existing=True
    # Если задача с таким ID уже есть в базе — заменить её
)
"""
