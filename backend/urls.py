from django.contrib import admin
from django.urls import path
from core.views import feed

urlpatterns = [
    path("admin/", admin.site.urls),
    path("feed/", feed),
]

