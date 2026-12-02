from django.urls import path
from . import views

urlpatterns = [
    path("", views.registration, name="registration"),
    path("results/", views.results, name="results"),
]