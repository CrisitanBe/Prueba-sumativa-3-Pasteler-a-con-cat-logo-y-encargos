
from datetime import date
from django import forms
from .models import Encargo
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class EncargoForm(forms.ModelForm):
    class Meta:
        model = Encargo
        fields = ['nombre', 'email', 'fecha_retiro', 'cantidad']
        widgets = {
            'fecha_retiro': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, producto=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.producto = producto

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']
        if cantidad < 1 or cantidad > 3:
            raise forms.ValidationError('La cantidad debe estar entre 1 y 3.')
        if self.producto is not None and cantidad > self.producto.stock:
            raise forms.ValidationError(f'Solo quedan {self.producto.stock} unidades disponibles.')
        return cantidad

    def clean_fecha_retiro(self):
        fecha = self.cleaned_data['fecha_retiro']
        if fecha < date.today():
            raise forms.ValidationError('La fecha de retiro no puede ser anterior a hoy.')
        return fecha

class RegistroForm(UserCreationForm):
    first_name = forms.CharField(label='Nombre', max_length=150)
    email = forms.EmailField(label='Correo')
    class Meta:
        model = User
        fields = ['username', 'first_name', 'email']
    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Ya existe una cuenta con ese correo.')
        return email
