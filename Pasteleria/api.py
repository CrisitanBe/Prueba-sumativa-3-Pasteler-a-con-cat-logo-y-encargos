from rest_framework import mixins, viewsets
from .models import Linea, Producto
from .serializers import LineaSerializer, ProductoSerializer

class LineaViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Linea.objects.all()
    serializer_class = LineaSerializer

class ProductoViewSet(mixins.ListModelMixin,mixins.RetrieveModelMixin,viewsets.GenericViewSet):
    serializer_class = ProductoSerializer
    def get_queryset(self):
        productos = Producto.objects.select_related('linea').filter(disponible=True)
        linea = self.request.query_params.get('linea')
        if linea and linea.isdigit():
            productos = productos.filter(linea__id=linea)
        buscar = self.request.query_params.get('buscar')
        if buscar:
            productos = productos.filter(nombre__icontains=buscar)
        return productos