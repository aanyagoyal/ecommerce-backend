from celery import Celery

celery = Celery(
    "ecommerce",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0",
    include=["app.tasks.email"]
)

celery.conf.update(
    task_track_started=True,
)