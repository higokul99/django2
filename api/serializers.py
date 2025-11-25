from rest_framework import serializers
from players.models import PlayerProfile
from matches.models import Match, PlayerPerformance

class PlayerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayerProfile
        fields = '__all__'

class MatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Match
        fields = '__all__'

class PlayerPerformanceSerializer(serializers.ModelSerializer):
    strike_rate = serializers.ReadOnlyField()
    bowling_economy = serializers.ReadOnlyField()

    class Meta:
        model = PlayerPerformance
        fields = '__all__'
