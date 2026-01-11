
from django.contrib import admin
from django.urls import path
from etudiant.views import EtudiantModelMixin

urlpatterns = [
    path('etudiants', EtudiantModelMixin.as_view()),
    path('etudiant/<int:pk>', EtudiantModelMixin.as_view()),
    path('etudiant/<int:pk>/update', EtudiantModelMixin.as_view()),
    path('<int:pk>/delete',EtudiantModelMixin.as_view()),
    path('create/', EtudiantModelMixin.as_view()),
]
