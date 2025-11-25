from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum, Avg
from players.models import PlayerProfile
from matches.models import Match, PlayerPerformance
from .serializers import PlayerProfileSerializer, MatchSerializer, PlayerPerformanceSerializer

class PlayerProfileViewSet(viewsets.ModelViewSet):
    queryset = PlayerProfile.objects.all()
    serializer_class = PlayerProfileSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['clubs', 'batting_style']

class MatchViewSet(viewsets.ModelViewSet):
    queryset = Match.objects.all()
    serializer_class = MatchSerializer

class PlayerPerformanceViewSet(viewsets.ModelViewSet):
    queryset = PlayerPerformance.objects.all()
    serializer_class = PlayerPerformanceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['match', 'player']

    def get_queryset(self):
        return PlayerPerformance.objects.filter(player__user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(player=self.request.user.playerprofile)

    def perform_update(self, serializer):
        serializer.save(player=self.request.user.playerprofile)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def player_stats(request, player_id):
    """
    Returns aggregate statistics for a given player.
    """
    performances = PlayerPerformance.objects.filter(player_id=player_id)
    stats = performances.aggregate(
        total_runs=Sum('runs_scored'),
        average_runs=Avg('runs_scored'),
        total_wickets=Sum('wickets_taken')
    )
    return Response(stats)
