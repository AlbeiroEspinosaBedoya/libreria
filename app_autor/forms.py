from django import forms
from .models import Autor


class AutorForm(forms.ModelForm):
    """Formulario para crear y editar autores"""
    
    fechaNacimiento = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
            'placeholder': 'YYYY-MM-DD'
        }),
        label='Fecha de Nacimiento'
    )

    class Meta:
        model = Autor
        fields = ['nombre', 'nacionalidad', 'fechaNacimiento']
        labels = {
            'nombre': 'Nombre del Autor',
            'nacionalidad': 'Nacionalidad',
            'fechaNacimiento': 'Fecha de Nacimiento'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el nombre del autor',
                'maxlength': '200'
            }),
            'nacionalidad': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese la nacionalidad',
                'maxlength': '100'
            }),
        }
