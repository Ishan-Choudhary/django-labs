from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.TextField(blank=False)

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.TextField(blank = False, unique = True)

    def __str__(self):
        return self.name

class Book(models.Model):
    name = models.TextField(blank = False)
    author = models.ForeignKey(to=Author, on_delete=models.CASCADE)
    tags = models.ManyToManyField(to=Tag, blank=True)

    
    def __str__(self):
        return f"Book: {self.name}, Author: {self.author.name}"
