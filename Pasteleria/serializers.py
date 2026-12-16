from rest_framework import serializers
from .models import Linea, Producto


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