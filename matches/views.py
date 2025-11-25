from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from .models import PlayerPerformance
from users.decorators import club_owner_required, organiser_required

@method_decorator(club_owner_required, name='dispatch')
class ClubPerformanceApprovalView(LoginRequiredMixin, ListView):
    model = PlayerPerformance
    template_name = 'matches/performance_approval.html'
    context_object_name = 'performances'

    def get_queryset(self):
        return PlayerPerformance.objects.filter(player__clubs__owner=self.request.user, status='PENDING')

@club_owner_required
def approve_performance(request, performance_id):
    performance = get_object_or_404(PlayerPerformance, id=performance_id)
    if performance.player.clubs.filter(owner=request.user).exists():
        performance.status = 'APPROVED_BY_CLUB'
        performance.save()
    return redirect('club_performance_approval')

@method_decorator(organiser_required, name='dispatch')
class OrganiserPerformanceVerificationView(LoginRequiredMixin, ListView):
    model = PlayerPerformance
    template_name = 'matches/performance_verification.html'
    context_object_name = 'performances'

    def get_queryset(self):
        return PlayerPerformance.objects.filter(match__organiser__user=self.request.user, status='APPROVED_BY_CLUB')

@organiser_required
def verify_performance(request, performance_id):
    performance = get_object_or_404(PlayerPerformance, id=performance_id)
    if performance.match.organiser.user == request.user:
        performance.status = 'VERIFIED_BY_ORGANISER'
        performance.save()
    return redirect('organiser_performance_verification')
