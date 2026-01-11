
from django.contrib import admin
from django.urls import path, include
from .routers import router,routeronlyget


urlpatterns = [
    path('etudiants/vs/',include(router.urls)),
    path('etudiants/vs/',include(routeronlyget.urls)),
]
