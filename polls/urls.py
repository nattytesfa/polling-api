from django.urls import path
from . import views

urlpatterns = [
    path('', views.PollListView.as_view(), name='poll-list'),
    path('<int:pk>/', views.PollDetailView.as_view(), name='poll-detail'),
    # We'll add more endpoints later
]
