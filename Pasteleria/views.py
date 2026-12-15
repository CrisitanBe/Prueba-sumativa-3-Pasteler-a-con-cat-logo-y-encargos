from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Linea, Encargo
from .forms import EncargoForm, RegistroForm
from django.contrib.auth.views import redirect_to_login
from django.contrib.auth.decorators import login_required


def inicio(request):
    productos = Producto.objects.select_related('linea').filter(disponible=True)
    linea = request.GET.get('linea')
    if linea:
        productos = productos.filter(linea__id=linea)
    q = request.GET.get('q')
    if q:
        productos = productos.filter(nombre__icontains=q)
    return render(request, 'catalogo/inicio.html', {
        'productos': productos,
        'lineas': Linea.objects.all(),
    })


def detalle(request, id):
    producto = get_object_or_404(
        Producto.objects.select_related('linea'),
        id=id, disponible=True)
    if request.method == 'POST' and not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    if request.method == 'POST' and not producto.agotado:
        form = EncargoForm(request.POST, producto=producto)
        if form.is_valid():
            encargo = form.save(commit=False)
            encargo.producto = producto
            encargo.cuenta = request.user
            encargo.nombre = request.user.first_name or request.user.username
            encargo.email = request.user.email
            encargo.save()
            producto.stock -= encargo.cantidad
            producto.save()
            messages.success(request, 'Encargo registrado.')
            return redirect('catalogo:comprobante', id=encargo.id)
    else:
        form = EncargoForm(producto=producto)
    return render(request, 'catalogo/detalle.html',
                  {'producto': producto, 'form': form})



@login_required
def comprobante(request, id):
    encargo = get_object_or_404(
        Encargo.objects.select_related('producto'),
        id=id, cuenta=request.user)
    return render(request, 'catalogo/comprobante.html',
                  {'encargo': encargo})


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cuenta creada. Ya puedes iniciar sesión.')
            return redirect('catalogo:login')
    else:
        form = RegistroForm()
    return render(request, 'catalogo/registro.html', {'form': form})

@login_required
def mis_encargos(request):
    encargos = (Encargo.objects.filter(cuenta=request.user)
                .select_related('producto').order_by('-creado'))
    return render(request, 'catalogo/mis_encargos.html',
                  {'encargos': encargos})