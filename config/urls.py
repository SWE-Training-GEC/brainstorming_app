# config/urls.py
from django.contrib import admin
from django.urls import path, include  # <-- Add ', include' right here!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls'))
]