from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from .models import Club
from players.models import ClubMembership
from users.decorators import club_owner_required

class ClubListView(ListView):
    model = Club
    template_name = 'clubs/club_list.html'
    context_object_name = 'clubs'

class ClubDetailView(DetailView):
    model = Club
    template_name = 'clubs/club_detail.html'
    context_object_name = 'club'

@method_decorator(club_owner_required, name='dispatch')
class MembershipRequestListView(LoginRequiredMixin, ListView):
    model = ClubMembership
    template_name = 'clubs/membership_requests.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return ClubMembership.objects.filter(club__owner=self.request.user, is_approved=False)

@club_owner_required
def approve_membership(request, request_id):
    membership_request = get_object_or_404(ClubMembership, id=request_id)
    if membership_request.club.owner == request.user:
        membership_request.is_approved = True
        membership_request.save()
    return redirect('membership_requests')
