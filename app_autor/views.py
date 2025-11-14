from django.shortcuts import render, redirect
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Autor
from .forms import AutorForm


class AutorCreateView(CreateView):
    """Vista para crear un nuevo autor"""
    model = Autor
    form_class = AutorForm
    template_name = 'app_autor/autor_form.html'
    success_url = reverse_lazy('autor_success')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Crear Nuevo Autor'
        context['accion'] = 'Crear'
        return context


class AutorUpdateView(UpdateView):
    """Vista para editar un autor existente"""
    model = Autor
    form_class = AutorForm
    template_name = 'app_autor/autor_form.html'
    
    def get_success_url(self):
        return reverse_lazy('autor_detail', kwargs={'pk': self.object.pk})
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Autor: {self.object.nombre}'
        context['accion'] = 'Actualizar'
        return context


class AutorDeleteView(DeleteView):
    """Vista para eliminar un autor"""
    model = Autor
    template_name = 'app_autor/autor_confirm_delete.html'
    success_url = reverse_lazy('autor_list')


class AutorListView(ListView):
    """Vista para listar todos los autores"""
    model = Autor
    template_name = 'app_autor/autor_list.html'
    context_object_name = 'autores'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Lista de Autores'
        return context


class AutorDetailView(DetailView):
    """Vista para mostrar detalles de un autor"""
    model = Autor
    template_name = 'app_autor/autor_detail.html'
    context_object_name = 'autor'


def autor_success(request):
    """Vista de confirmación de autor creado exitosamente"""
    return render(request, 'app_autor/autor_success.html')
