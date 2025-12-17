from rest_framework import serializers
from .models import Reserva

class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = "__all__"


    def validate_cantidad_personas(self, value):
        if not (1 <= value <= 15):
            raise serializers.ValidationError("La cantidad de personas debe estar entre 1 y 15.")
        return value


    def validate(self, attrs):
        nombre = attrs.get("nombre")
        if nombre is not None and not str(nombre).strip():
            raise serializers.ValidationError({"nombre": "El nombre es obligatorio."})

        telefono = attrs.get("telefono")
        if telefono is not None and not str(telefono).strip():
            raise serializers.ValidationError({"telefono": "El teléfono es obligatorio."})

        return attrs
