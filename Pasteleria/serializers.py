from rest_framework import serializers
from .models import Linea, Producto
from datetime import date
from rest_framework import serializers
from .models import Linea, Producto, Encargo


class LineaSerializer(serializers.ModelSerializer):
    class Meta:
            model = Linea
            fields = ['id', 'nombre']

class ProductoSerializer(serializers.ModelSerializer):
    linea = serializers.ReadOnlyField(source='linea.nombre')
    agotado = serializers.ReadOnlyField()
    foto = serializers.SerializerMethodField()
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'descripcion', 'linea', 'precio','porciones', 'apto_celiacos', 'stock', 'agotado','disponible', 'foto']
        read_only_fields = ['nombre', 'descripcion', 'porciones','apto_celiacos']
def get_foto(self, obj):
    request = self.context.get('request')
    return request.build_absolute_uri(obj.foto_url)

class EncargoSerializer(serializers.ModelSerializer):
    producto = serializers.PrimaryKeyRelatedField(
        queryset=Producto.objects.filter(disponible=True))
    producto_nombre = serializers.ReadOnlyField(source='producto.nombre')
    cuenta = serializers.ReadOnlyField(source='cuenta.username')
    codigo = serializers.ReadOnlyField()
    total = serializers.ReadOnlyField()
    class Meta:
         model = Encargo
    fields = ['id', 'codigo', 'cuenta', 'producto', 'producto_nombre','cantidad', 'fecha_retiro', 'total', 'creado']

    def validate_cantidad(self, valor):
        if valor < 1 or valor > 3:
            raise serializers.ValidationError('La cantidad debe estar entre 1 y 3.')
        return valor

    def validate_fecha_retiro(self, fecha):
        if fecha < date.today():
            raise serializers.ValidationError('La fecha de retiro no puede ser anterior a hoy.')
        return fecha

    def validate(self, datos):
        producto = datos['producto']
        if producto.agotado:
            raise serializers.ValidationError('El producto está agotado.')
        cantidad = datos.get('cantidad', 1)
        if cantidad > producto.stock:
            raise serializers.ValidationError(f'Solo quedan {producto.stock} unidades disponibles.')
        return datos