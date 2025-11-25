from django.db import models
from users.models import CustomUser
from clubs.models import Club

class PlayerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, limit_choices_to={'user_type': 'PLAYER'})
    date_of_birth = models.DateField(null=True, blank=True)
    batting_style = models.CharField(max_length=50, null=True, blank=True)
    bowling_style = models.CharField(max_length=50, null=True, blank=True)
    profile_picture = models.ImageField(upload_to='player_profiles/', null=True, blank=True)
    jersey_number = models.PositiveIntegerField(null=True, blank=True)
    clubs = models.ManyToManyField(Club, through='ClubMembership')

    def __str__(self):
        return self.user.username

class ClubMembership(models.Model):
    player = models.ForeignKey(PlayerProfile, on_delete=models.CASCADE)
    club = models.ForeignKey(Club, on_delete=models.CASCADE)
    join_date = models.DateField()
    is_approved = models.BooleanField(default=False)

    class Meta:
        unique_together = ('player', 'club')
