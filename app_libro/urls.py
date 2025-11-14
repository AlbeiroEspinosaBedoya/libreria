from django.urls import path
from . import views

urlpatterns = [
    path('crear/', views.LibroCreateView.as_view(), name='libro_create'),
    path('exito/', views.libro_success, name='libro_success'),
    path('', views.LibroListView.as_view(), name='libro_list'),
    path('<int:pk>/', views.LibroDetailView.as_view(), name='libro_detail'),
    path('<int:pk>/editar/', views.LibroUpdateView.as_view(), name='libro_update'),
    path('<int:pk>/eliminar/', views.LibroDeleteView.as_view(), name='libro_delete'),
]
