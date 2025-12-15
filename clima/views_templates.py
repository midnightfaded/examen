from django.conf import settings
from django.shortcuts import render
from .models import WeatherRecord
from .services import get_weather

def consulta_clima(request):
    data = None
    error = None

    ciudad = (request.GET.get("ciudad") or "").strip()
    guardar = (request.GET.get("guardar") == "1")

    if ciudad:
        try:
            if not settings.WEATHERAPI_KEY:
                raise RuntimeError("Falta WEATHERAPI_KEY en .env")

            data = get_weather(ciudad, settings.WEATHERAPI_KEY)

            if guardar:
                WeatherRecord.objects.create(
                    ciudad=data["ciudad"],
                    pais=data["pais"],
                    temperatura_c=data["temperatura_c"],
                    sensacion_c=data["sensacion_c"],
                    humedad_pct=data["humedad_pct"],
                    viento_kph=data["viento_kph"],
                    condicion=data["condicion"],
                    raw=data["raw"],
                )
        except Exception as e:
            error = str(e)

    return render(request, "consulta.html", {"data": data, "error": error})


def historial(request):
    registros = WeatherRecord.objects.all()[:200]
    return render(request, "historial.html", {"registros": registros})
