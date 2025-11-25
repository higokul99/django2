from django.urls import path
from .views import ClubListView, ClubDetailView, MembershipRequestListView, approve_membership

urlpatterns = [
    path('clubs/', ClubListView.as_view(), name='club_list'),
    path('clubs/<int:pk>/', ClubDetailView.as_view(), name='club_detail'),
    path('clubs/requests/', MembershipRequestListView.as_view(), name='membership_requests'),
    path('clubs/requests/<int:request_id>/approve/', approve_membership, name='approve_membership'),
]
