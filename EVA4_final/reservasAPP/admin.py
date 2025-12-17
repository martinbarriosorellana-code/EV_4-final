from django.contrib import admin
from .models import Reserva

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "telefono", "fecha_reserva", "hora", "cantidad_personas", "estado")
    list_filter = ("estado", "fecha_reserva")
    search_fields = ("nombre", "telefono")
    ordering = ("fecha_reserva", "hora")
