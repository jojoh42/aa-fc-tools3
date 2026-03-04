"""App URLs"""

# Third Party
# AA Example App
from example import views

# Django
from django.urls import path

app_name: str = "aa-fc-tools"

urlpatterns = [
    path("", views.index, name="index"),
]
