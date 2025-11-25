from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from .models import PlayerProfile
from matches.models import PlayerPerformance
from users.decorators import player_required

class PlayerListView(ListView):
    model = PlayerProfile
    template_name = 'players/player_list.html'
    context_object_name = 'players'

class PlayerDetailView(DetailView):
    model = PlayerProfile
    template_name = 'players/player_detail.html'
    context_object_name = 'player'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['performances'] = PlayerPerformance.objects.filter(player=self.object)
        return context

@method_decorator(player_required, name='dispatch')
class PlayerPerformanceCreateView(LoginRequiredMixin, CreateView):
    model = PlayerPerformance
    template_name = 'players/playerperformance_form.html'
    fields = ['match', 'runs_scored', 'balls_faced', 'fours', 'sixes', 'wickets_taken', 'runs_conceded', 'overs_bowled', 'maiden_overs', 'catches', 'run_outs', 'stumpings']

    def form_valid(self, form):
        form.instance.player = self.request.user.playerprofile
        return super().form_valid(form)

@method_decorator(player_required, name='dispatch')
class PlayerPerformanceUpdateView(LoginRequiredMixin, UpdateView):
    model = PlayerPerformance
    template_name = 'players/playerperformance_form.html'
    fields = ['match', 'runs_scored', 'balls_faced', 'fours', 'sixes', 'wickets_taken', 'runs_conceded', 'overs_bowled', 'maiden_overs', 'catches', 'run_outs', 'stumpings']

    def get_queryset(self):
        return PlayerPerformance.objects.filter(player=self.request.user.playerprofile)
