from django.urls import include, path
from rest_framework.routers import DefaultRouter
from etudiant.views import EtudiantsViewset,EtudiantsOnlyget


router = DefaultRouter()
router.register('students', EtudiantsViewset, basename='student')


routeronlyget = DefaultRouter()
routeronlyget.register('get/students', EtudiantsOnlyget, basename='studentget')

urlpatterns= [
    path('students',include(router.urls)),
    path('studentsonlyget',include(routeronlyget.urls)),
    ]