from django.urls import path
from . import views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('signin/', views.SignInView.as_view(), name='signin'),
    path('signout/', views.SignOutView.as_view(), name='signout'),
    path('create_request/', views.CreateRequestView.as_view(), name='create_request'),
    path('create_feedback/<int:request_id>/', views.CreateFeedbackView.as_view(), name='create_feedback'),
    path('admin_dashboard/', views.AdminDashboardView.as_view(), name='admin_dashboard'),
    path('admin_dashboard/<int:request_id>/', views.AdminDashboardView.as_view(), name='admin_update'),
]
