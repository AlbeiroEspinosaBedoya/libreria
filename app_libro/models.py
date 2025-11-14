from django.db import models
from app_autor.models import Autor

# Create your models here.

class Libro(models.Model):
    """Modelo para gestionar Libros"""
    titulo = models.CharField(max_length=300, unique=True)
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name='libros')
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    isbn = models.CharField(max_length=20, unique=True, verbose_name="ISBN")
    descripcion = models.TextField(blank=True, null=True)
    fecha_publicacion = models.DateField(blank=True, null=True, verbose_name="Fecha de Publicación")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['titulo']
        verbose_name = 'Libro'
        verbose_name_plural = 'Libros'

    def __str__(self):
        return f"{self.titulo} - {self.autor.nombre}"
