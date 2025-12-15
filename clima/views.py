from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import WeatherRecord
from .services import get_weather

@api_view(["GET"])
def clima_api(request):
    ciudad = (request.GET.get("ciudad") or "").strip()
    guardar = (request.GET.get("guardar") or "0").lower() in ("1", "true", "si")

    if not ciudad:
        return Response({"error": "Debes enviar ?ciudad=Temuco"}, status=status.HTTP_400_BAD_REQUEST)

    if not settings.WEATHERAPI_KEY:
        return Response({"error": "Falta WEATHERAPI_KEY en .env"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    try:
        data = get_weather(ciudad, settings.WEATHERAPI_KEY)
    except Exception as e:
        return Response({"error": "No se pudo obtener el clima", "detalle": str(e)}, status=status.HTTP_502_BAD_GATEWAY)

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

    return Response({
        "ciudad": data["ciudad"],
        "pais": data["pais"],
        "temperatura_c": data["temperatura_c"],
        "sensacion_c": data["sensacion_c"],
        "humedad_pct": data["humedad_pct"],
        "viento_kph": data["viento_kph"],
        "condicion": data["condicion"],
        "guardado": guardar,
    })
