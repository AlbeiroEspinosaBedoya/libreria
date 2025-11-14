from django.shortcuts import render
from django.views.generic import TemplateView, CreateView, ListView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Libro
from .forms import LibroForm

# Create your views here.

class IndexView(TemplateView):
    template_name = 'index.html'


class LibroCreateView(CreateView):
    """Vista para crear un nuevo libro"""
    model = Libro
    form_class = LibroForm
    template_name = 'app_libro/libro_form.html'
    success_url = reverse_lazy('libro_success')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Crear Nuevo Libro'
        context['accion'] = 'Crear'
        return context


class LibroListView(ListView):
    """Vista para listar todos los libros"""
    model = Libro
    template_name = 'app_libro/libro_list.html'
    context_object_name = 'libros'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Lista de Libros'
        return context


class LibroDetailView(DetailView):
    """Vista para mostrar detalles de un libro"""
    model = Libro
    template_name = 'app_libro/libro_detail.html'
    context_object_name = 'libro'


class LibroUpdateView(UpdateView):
    """Vista para editar un libro"""
    model = Libro
    form_class = LibroForm
    template_name = 'app_libro/libro_form.html'
    success_url = reverse_lazy('libro_success')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Libro: {self.object.titulo}'
        context['accion'] = 'Actualizar'
        return context


class LibroDeleteView(DeleteView):
    """Vista para eliminar un libro"""
    model = Libro
    template_name = 'app_libro/libro_confirm_delete.html'
    success_url = reverse_lazy('libro_list')
    context_object_name = 'libro'


def libro_success(request):
    """Vista de confirmación de libro creado/editado exitosamente"""
    return render(request, 'app_libro/libro_success.html')
