from django.db import models

# Create your models here.

class Autor(models.Model):
    """Modelo para gestionar Autores"""
    nombre = models.CharField(max_length=200, unique=True)
    nacionalidad = models.CharField(max_length=100)
    fechaNacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'

    def __str__(self):
        return f"{self.nombre} ({self.nacionalidad})"
