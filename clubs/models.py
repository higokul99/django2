from django.db import models
from users.models import CustomUser

class Club(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    founded_date = models.DateField(null=True, blank=True)
    logo = models.ImageField(upload_to='club_logos/', null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    owner = models.OneToOneField(CustomUser, on_delete=models.CASCADE, limit_choices_to={'user_type': 'CLUB_OWNER'})

    def __str__(self):
        return self.name
