from django.urls import path
from . import views

urlpatterns = [
    path('crear/', views.AutorCreateView.as_view(), name='autor_create'),
    path('exito/', views.autor_success, name='autor_success'),
    path('', views.AutorListView.as_view(), name='autor_list'),
    path('<int:pk>/', views.AutorDetailView.as_view(), name='autor_detail'),
    path('<int:pk>/editar/', views.AutorUpdateView.as_view(), name='autor_edit'),
    path('<int:pk>/eliminar/', views.AutorDeleteView.as_view(), name='autor_delete'),
]
