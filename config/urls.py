from django.contrib import admin
from django.urls import path

from tracker.views import companies, health, applications

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", health),
    path("companies/", companies),
    path("applications/", applications),
]