from os import name
from django.db import models

# Create your models here.
class Account(models.Model):
    name = models.TextField(blank=False)
    bal = models.IntegerField(blank=True, default=0)


    def __str__(self):
        return f"{self.name} - {self.bal}"

from django.db import models

class Job(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("processing", "Processing"),
        ("done", "Done"),
    ]

    name = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    def __str__(self):
        return f"{self.name} ({self.status})"
