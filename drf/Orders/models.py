from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Order(models.Model):
    item = models.TextField(blank = False)
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.item} - {self.user.username}"
