
from django.db import models


class Event(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()
    venue = models.CharField(max_length=200)
    date = models.DateTimeField()
    image = models.ImageField(
        upload_to='events/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class EventRegistration(models.Model):

    member = models.ForeignKey(
        'members.Member',
        on_delete=models.CASCADE
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE
    )

    registration_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('member', 'event')

    def __str__(self):
        return f"{self.member} - {self.event}"
