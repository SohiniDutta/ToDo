from django.db import models
import datetime

# Create your models here.
class task(models.Model):
    taskname   = models.CharField(256)
    done       = models.BooleanField(default=False)
    date       = models.DateField()
    time       = models.TimeField(default=datetime.datetime.now().time())

    def __str__(self):
        return self.taskname
