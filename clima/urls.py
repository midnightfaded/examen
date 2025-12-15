from django.urls import path
from .views import clima_api
from .views_templates import consulta_clima, historial

urlpatterns = [
    path("", consulta_clima, name="consulta"),
    path("historial/", historial, name="historial"),
    path("api/clima/", clima_api, name="api_clima"),
]
