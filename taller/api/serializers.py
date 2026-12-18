from rest_framework import serializers

from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo


def calcular_dv(cuerpo):
    suma = 0
    multiplicador = 2
    for digito in reversed(cuerpo):
        suma += int(digito) * multiplicador
        multiplicador += 1
        if multiplicador > 7:
            multiplicador = 2
    resultado = 11 - (suma % 11)
    if resultado == 11:
        return "0"
    if resultado == 10:
        return "K"
    return str(resultado)


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"

    def validate_rut(self, value):
        if " " in value:
            raise serializers.ValidationError("El RUT no debe contener espacios.")

        limpio = value.replace(".", "").replace("-", "").upper()
        cuerpo = limpio[:-1]
        dv = limpio[-1:]

        if not cuerpo.isdigit() or len(cuerpo) < 7 or len(cuerpo) > 8:
            raise serializers.ValidationError(
                "Formato de RUT inválido. Ejemplo válido: 12345678-5."
            )

        if calcular_dv(cuerpo) != dv:
            raise serializers.ValidationError(
                "El dígito verificador del RUT no es correcto."
            )

        rut = cuerpo + "-" + dv

        repetido = Cliente.objects.filter(rut=rut)
        if self.instance:
            repetido = repetido.exclude(pk=self.instance.pk)
        if repetido.exists():
            raise serializers.ValidationError("Ya existe un cliente con este RUT.")

        return rut


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = "__all__"


class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = "__all__"

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["propietario_nombre"] = instance.propietario.nombre
        return data

    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError("El año debe estar entre 1960 y 2027.")
        return value

    def validate_patente(self, value):
        if len(value) < 6:
            raise serializers.ValidationError(
                "La patente debe tener al menos 6 caracteres."
            )
        if not value.isalnum():
            raise serializers.ValidationError(
                "La patente solo puede tener letras y números, sin espacios ni guiones."
            )
        if value != value.upper():
            raise serializers.ValidationError("La patente debe estar en mayúsculas.")
        return value


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrdenTrabajo
        fields = "__all__"

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["vehiculo_patente"] = instance.vehiculo.patente
        data["categoria_nombre"] = instance.categoria.nombre
        return data

    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError("El costo total debe ser mayor a 0")
        return value
    
    def validate(self, data):
        if self.instance:
            estado = data.get("estado", self.instance.estado)
            diagnostico = data.get("diagnostico", self.instance.diagnostico)
            categoria = data.get("categoria", self.instance.categoria)
        else:
            estado = data.get("estado", "INGRESADA")
            diagnostico = data.get("diagnostico", "")
            categoria = data.get("categoria")

        if categoria is not None and not categoria.activa:
            raise serializers.ValidationError({
                "categoria": f"La categoría '{categoria.nombre}' está inactiva: no se pueden crear ni modificar órdenes con ella."
            })

        if estado == "FINALIZADA" and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                "diagnostico": "Para dejar la orden FINALIZADA, el diagnóstico debe tener al menos 15 caracteres."
            })

        return data
