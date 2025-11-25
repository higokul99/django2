from django.urls import path
from .views import ClubPerformanceApprovalView, approve_performance, OrganiserPerformanceVerificationView, verify_performance

urlpatterns = [
    path('matches/approve/', ClubPerformanceApprovalView.as_view(), name='club_performance_approval'),
    path('matches/approve/<int:performance_id>/', approve_performance, name='approve_performance'),
    path('matches/verify/', OrganiserPerformanceVerificationView.as_view(), name='organiser_performance_verification'),
    path('matches/verify/<int:performance_id>/', verify_performance, name='verify_performance'),
]
