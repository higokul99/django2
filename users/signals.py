from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser
from players.models import PlayerProfile
from clubs.models import Club
from organisers.models import Organiser

@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.user_type == 'PLAYER':
            PlayerProfile.objects.create(user=instance)
        elif instance.user_type == 'CLUB_OWNER':
            Club.objects.create(owner=instance)
        elif instance.user_type == 'ORGANISER':
            Organiser.objects.create(user=instance)
