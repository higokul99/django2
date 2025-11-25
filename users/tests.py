from django.test import TestCase
from .models import CustomUser
from players.models import PlayerProfile
from clubs.models import Club
from organisers.models import Organiser

class UserSignalTest(TestCase):

    def test_player_profile_created(self):
        user = CustomUser.objects.create_user(username='testplayer', password='password', user_type='PLAYER')
        self.assertTrue(PlayerProfile.objects.filter(user=user).exists())

    def test_club_owner_profile_created(self):
        user = CustomUser.objects.create_user(username='testclubowner', password='password', user_type='CLUB_OWNER')
        self.assertTrue(Club.objects.filter(owner=user).exists())

    def test_organiser_profile_created(self):
        user = CustomUser.objects.create_user(username='testorganiser', password='password', user_type='ORGANISER')
        self.assertTrue(Organiser.objects.filter(user=user).exists())
