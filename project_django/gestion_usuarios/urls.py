from django.urls import path
from . import views

app_name = 'gestion_usuarios'

urlpatterns = [
    path('index/', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('saludo/<str:nombre>/<int:edad>', views.saludo, name='presentacion'),
    path('inicio/', views.inicio, name='inicio'),
    path('saludo-autor/<int:autor_id>', views.saludo_autor, name='saludo-autor'),
    path('autores/', views.lista_autores, name='lista-autores')
]