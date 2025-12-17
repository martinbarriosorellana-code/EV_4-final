from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Reserva(models.Model):
    ESTADOS = [
        ("RESERVADO", "RESERVADO"),
        ("COMPLETADA", "COMPLETADA"),
        ("ANULADA", "ANULADA"),
        ("NO ASISTEN", "NO ASISTEN"),
    ]

    nombre = models.CharField(max_length=120)
    telefono = models.CharField(max_length=20)
    fecha_reserva = models.DateField()
    hora = models.TimeField()
    cantidad_personas = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(15)]
    )
    estado = models.CharField(max_length=20, choices=ESTADOS)
    observacion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} - {self.fecha_reserva} {self.hora} ({self.estado})"

    class Meta:
        ordering = ["fecha_reserva", "hora"]
