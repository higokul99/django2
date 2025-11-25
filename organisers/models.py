from django.db import models
from users.models import CustomUser

class Organiser(models.Model):
    company_name = models.CharField(max_length=100, null=True, blank=True)
    contact_number = models.CharField(max_length=20, null=True, blank=True)
    license_number = models.CharField(max_length=50, null=True, blank=True)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, limit_choices_to={'user_type': 'ORGANISER'})

    def __str__(self):
        return self.company_name
