
from django.db import models
from django.contrib.auth.models import User


class Member(models.Model):

    ROLE_CHOICES = [
        ('member', 'Member'),
        ('chairperson', 'Chairperson'),
        ('secretary', 'Secretary'),
        ('treasurer', 'Treasurer'),
        ('developer', 'Developer'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='member_profile'
    )

    admission_number = models.CharField(max_length=30, unique=True)
    course = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    role = models.CharField(
        max_length=30,
        choices=ROLE_CHOICES,
        default='member'
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
