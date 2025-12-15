from django.db import models

class WeatherRecord(models.Model):
    ciudad = models.CharField(max_length=100)
    pais = models.CharField(max_length=50, blank=True, default="")

    temperatura_c = models.FloatField()
    sensacion_c = models.FloatField()
    humedad_pct = models.IntegerField()
    viento_kph = models.FloatField()
    condicion = models.CharField(max_length=200)

    fetched_at = models.DateTimeField(auto_now_add=True)
    raw = models.JSONField(null=True, blank=True)

    class Meta:
        ordering = ["-fetched_at"]
