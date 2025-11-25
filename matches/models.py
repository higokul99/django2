from django.db import models
from django.core.validators import MinValueValidator
from organisers.models import Organiser
from players.models import PlayerProfile
from clubs.models import Club

class Match(models.Model):
    title = models.CharField(max_length=200)
    organiser = models.ForeignKey(Organiser, on_delete=models.CASCADE)
    date = models.DateTimeField()
    venue = models.CharField(max_length=100)
    team_a = models.ForeignKey(Club, related_name='team_a_matches', on_delete=models.CASCADE)
    team_b = models.ForeignKey(Club, related_name='team_b_matches', on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class PlayerPerformance(models.Model):
    player = models.ForeignKey(PlayerProfile, on_delete=models.CASCADE)
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    runs_scored = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    balls_faced = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    fours = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    sixes = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    wickets_taken = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    runs_conceded = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    overs_bowled = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])
    maiden_overs = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    catches = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    run_outs = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    stumpings = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])

    status = models.CharField(max_length=30, choices=[('PENDING', 'Pending'), ('APPROVED_BY_CLUB', 'Approved by Club'), ('VERIFIED_BY_ORGANISER', 'Verified by Organiser')], default='PENDING')


    class Meta:
        unique_together = ('player', 'match')

    @property
    def strike_rate(self):
        if self.balls_faced > 0:
            return (self.runs_scored / self.balls_faced) * 100
        return 0

    @property
    def bowling_economy(self):
        if self.overs_bowled > 0:
            return self.runs_conceded / self.overs_bowled
        return 0
