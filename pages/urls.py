from django.urls import path
from .views import brainstorming_dashboard

urlpatterns = [
    path('', brainstorming_dashboard, name='dashboard'),
]