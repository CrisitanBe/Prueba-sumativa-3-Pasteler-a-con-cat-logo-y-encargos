from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from Pasteleria.api import LineaViewSet, ProductoViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from Pasteleria.api import LineaViewSet, ProductoViewSet, EncargoViewSet

from django.urls import re_path
from django.views.static import serve

router = DefaultRouter()
router.register('lineas', LineaViewSet)
router.register('productos', ProductoViewSet, basename='producto')
router.register('encargos', EncargoViewSet, basename='encargo')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Pasteleria.urls')),
    path('api/', include(router.urls)),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtener'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_renovar'),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]