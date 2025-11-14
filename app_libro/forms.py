from django import forms
from .models import Libro


class LibroForm(forms.ModelForm):
    """Formulario para crear y editar libros"""
    
    fecha_publicacion = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
        }),
        label='Fecha de Publicación'
    )

    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'precio', 'isbn', 'descripcion', 'fecha_publicacion']
        labels = {
            'titulo': 'Título del Libro',
            'autor': 'Autor',
            'precio': 'Precio (USD)',
            'isbn': 'ISBN',
            'descripcion': 'Descripción',
            'fecha_publicacion': 'Fecha de Publicación'
        }
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el título del libro',
                'maxlength': '300'
            }),
            'autor': forms.Select(attrs={
                'class': 'form-control',
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0'
            }),
            'isbn': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el ISBN',
                'maxlength': '20'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese una descripción del libro',
                'rows': 5
            }),
        }
