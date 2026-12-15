from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'catalogo'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('producto/<int:id>/', views.detalle, name='detalle'),
    path('encargo/<int:id>/comprobante/', views.comprobante, name='comprobante'),
    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(
        template_name='catalogo/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('mis-encargos/', views.mis_encargos, name='mis_encargos'),
]