# Django
from django.urls import path

from . import views

app_name = "aa_fc_tools"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
]
