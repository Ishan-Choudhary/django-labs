import os
import sys
import time
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Transact.settings")
django.setup()

from django.db import transaction
from .models import Job

worker_id = sys.argv[1] if len(sys.argv) > 1 else "1"

while True:
    with transaction.atomic():
        # Grabs the first unlocked pending job; skips any locked by another worker
        job = (
            Job.objects.select_for_update(skip_locked=True)
            .filter(status="pending")
            .order_by("id")
            .first()
        )

        if not job:
            print(f"[Worker {worker_id}] No pending jobs left. Exiting.")
            break

        print(f"[Worker {worker_id}] Claimed {job.name}")
        job.status = "processing"
        job.save()

        # Simulate work while holding the row lock
        time.sleep(5)

        job.status = "done"
        job.save()
        print(f"[Worker {worker_id}] Finished {job.name}")
