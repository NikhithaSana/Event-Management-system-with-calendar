from django.db import models
from django.utils import timezone 
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    calendar = models.DateField(default=timezone.now)


    def __str__(self):
        return self.title 