from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('PLAYER', 'Player'),
        ('CLUB_OWNER', 'Club Owner'),
        ('ORGANISER', 'Organiser'),
        ('ADMIN', 'Admin'),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)
