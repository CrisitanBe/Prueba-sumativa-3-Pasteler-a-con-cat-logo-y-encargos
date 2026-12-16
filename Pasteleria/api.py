from rest_framework import mixins, permissions, viewsets
from .models import Linea, Producto, Encargo
from .serializers import LineaSerializer, ProductoSerializer, EncargoSerializer

class LineaViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Linea.objects.all()
    serializer_class = LineaSerializer

class ProductoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,):
    serializer_class = ProductoSerializer
    http_method_names = ["get", "patch", "head", "options"]

    def get_permissions(self):
        if self.action == "partial_update":
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        productos = Producto.objects.select_related("linea")
        usuario = self.request.user
        if not (usuario.is_authenticated and usuario.is_staff):
            productos = productos.filter(disponible=True)
        linea = self.request.query_params.get("linea")
        if linea and linea.isdigit():
            productos = productos.filter(linea__id=linea)
        buscar = self.request.query_params.get("buscar")
        if buscar:
            productos = productos.filter(nombre__icontains=buscar)
        return productos




class EncargoViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,):
    serializer_class = EncargoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return (
            Encargo.objects.filter(cuenta=self.request.user)
            .select_related("producto")
        )

    def perform_create(self, serializer):
        usuario = self.request.user
        encargo = serializer.save(
            cuenta=usuario,
            nombre=usuario.first_name or usuario.username,
            email=usuario.email,
        )
        producto = encargo.producto
        producto.stock -= encargo.cantidad
        producto.save()