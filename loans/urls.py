from django.urls import path
from . import views

urlpatterns = [
    path("", views.form, name="form"),
    path("apply/", views.apply, name="apply"),
]
