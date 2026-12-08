from django.urls import path

from teste import views

urlpatterns = [
    path("api/status", views.status),
    path("api/hello", views.hello),
    path("api/visitas", views.visit),
]
