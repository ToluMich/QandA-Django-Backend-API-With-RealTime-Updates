from django.contrib import admin
from django.urls import path, include

from questions_app import views

urlpatterns = [
    path('handle-questions', views.handle_questions, name='handle_questions'),
    path('flush-database', views.flush_database, name='flush_database'),
]
