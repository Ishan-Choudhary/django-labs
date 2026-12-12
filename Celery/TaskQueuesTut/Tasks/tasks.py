from celery import shared_task
import random

@shared_task(
    bind = True,
    autoretry_for=(RuntimeError,),
    retry_jitter=True,
    retry_backoff=True,
    max_retries=5
)
def failing_70p_task(self):
    if random.random() > 0.7:
        return "Success"

    raise RuntimeError("Simulated random failure (70% chance)")

@shared_task
def slow_task(acks_late=True):
    import time
    print("Started!")
    time.sleep(30)
    print("Finished")
