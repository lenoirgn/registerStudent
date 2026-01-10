
from django.contrib import admin
from django.urls import path
from etudiant.views import etudiant_list,etudiant_detail,etudiant_create,etudiant_update,etudiant_delete


urlpatterns = [
    path('etudiants', etudiant_list),
    path('etudiant/<int:pk>', etudiant_detail),
    path('etudiant/<int:pk>/update', etudiant_update),
    path('<int:pk>/delete',etudiant_delete ),
    path('create/', etudiant_create),

]
