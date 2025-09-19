from django import forms
from .models import Estudiante, Administrador, Publicacion

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = '__all__'

class AdministradorForm(forms.ModelForm):
    class Meta:
        model = Administrador
        fields = '__all__'

class PublicacionForm(forms.ModelForm):
    class Meta:
        model = Publicacion
        fields = '__all__'