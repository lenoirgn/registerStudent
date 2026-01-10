
from django.contrib import admin
from django.urls import path
from etudiant.views import EtudiantsList,EtudiantsDelete,EtudiantsUpdate,EtudiantsCreat,EtudiantsDetail


urlpatterns = [
    path('etudiants', EtudiantsList.as_view()),
    path('etudiant/<int:pk>', EtudiantsDetail.as_view()),
    path('etudiant/<int:pk>/update', EtudiantsUpdate.as_view()),
    path('<int:pk>/delete',EtudiantsDelete.as_view() ),
    path('create/', EtudiantsCreat.as_view()),

]
