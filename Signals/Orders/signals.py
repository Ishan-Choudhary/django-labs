from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Order


@receiver(post_save, sender=Order)
def send_order_email(sender, instance, created, **kwargs):
    if created:
        transaction.on_commit(
            lambda: print(f"Sending email for Order #{instance.id}: {instance.item}")
        )
