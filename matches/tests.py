from django.test import TestCase
from .models import PlayerPerformance

class PlayerPerformanceModelTest(TestCase):

    def test_strike_rate_calculation(self):
        performance = PlayerPerformance(runs_scored=100, balls_faced=50)
        self.assertEqual(performance.strike_rate, 200.0)

    def test_bowling_economy_calculation(self):
        performance = PlayerPerformance(runs_conceded=50, overs_bowled=10.0)
        self.assertEqual(performance.bowling_economy, 5.0)
