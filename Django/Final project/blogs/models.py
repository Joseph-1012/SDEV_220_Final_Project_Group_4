from django.conf import settings
from django.db import models
from django.utils import timezone


class Tags(models.Model):
    tag = models.CharField(max_length=20, null=False)

    def __str__(self):
        return self.tag


class Profile(models.Model):
    userName = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    description = models.TextField()
    tags = models.ManyToManyField(Tags)
    created_date = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=False)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return str(self.userName)


class Scheduler(models.Model):
    companyName = models.CharField(max_length=35)
    offer = models.TextField()