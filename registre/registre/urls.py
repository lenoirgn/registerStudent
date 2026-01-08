
from django.contrib import admin
from django.urls import path
from etudiant.views import etudiant_list,etudiant_detail


urlpatterns = [
    path('etudiants', etudiant_list),
path('etudiant/<int:pk>', etudiant_detail),
]
