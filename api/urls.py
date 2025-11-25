from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PlayerProfileViewSet, MatchViewSet, PlayerPerformanceViewSet, player_stats

router = DefaultRouter()
router.register(r'players', PlayerProfileViewSet)
router.register(r'matches', MatchViewSet)
router.register(r'performances', PlayerPerformanceViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('players/<int:player_id>/stats/', player_stats, name='player_stats'),
]
