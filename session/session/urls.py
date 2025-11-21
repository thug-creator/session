from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path("", views.index),
    path("create/", views.create),
    path("create_of_grade/<int:id>", views.create_of_grade),
]
