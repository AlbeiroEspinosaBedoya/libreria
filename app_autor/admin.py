from django.contrib import admin
from .models import Autor

# Register your models here.

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'nacionalidad', 'fechaNacimiento', 'fecha_creacion')
    list_filter = ('nacionalidad', 'fecha_creacion')
    search_fields = ('nombre', 'nacionalidad')
    ordering = ('nombre',)
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
    
    fieldsets = (
        ('Información General', {
            'fields': ('nombre', 'nacionalidad', 'fechaNacimiento')
        }),
        ('Timestamps', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )
