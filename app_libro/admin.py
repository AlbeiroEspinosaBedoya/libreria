from django.contrib import admin
from .models import Libro

# Register your models here.

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'isbn', 'precio', 'fecha_publicacion', 'fecha_creacion')
    list_filter = ('autor', 'fecha_publicacion', 'fecha_creacion')
    search_fields = ('titulo', 'isbn', 'autor__nombre')
    ordering = ('titulo',)
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
    
    fieldsets = (
        ('Información General', {
            'fields': ('titulo', 'autor', 'isbn', 'precio')
        }),
        ('Detalles', {
            'fields': ('descripcion', 'fecha_publicacion')
        }),
        ('Timestamps', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )
