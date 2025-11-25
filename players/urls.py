from django.urls import path
from .views import PlayerListView, PlayerDetailView, PlayerPerformanceCreateView, PlayerPerformanceUpdateView

urlpatterns = [
    path('players/', PlayerListView.as_view(), name='player_list'),
    path('players/<int:pk>/', PlayerDetailView.as_view(), name='player_detail'),
    path('players/performance/add/', PlayerPerformanceCreateView.as_view(), name='playerperformance_create'),
    path('players/performance/<int:pk>/edit/', PlayerPerformanceUpdateView.as_view(), name='playerperformance_update'),
]
