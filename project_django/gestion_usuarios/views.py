from django.shortcuts import render
from django.http import HttpResponse
from . import models

def home(request):
    return HttpResponse('<h1>Hola mundo</h1>')

def saludo(request, nombre, edad):
    return HttpResponse(f"Hola {nombre} y tengo {edad} años")

def index(request):
    return render(request, 'index_prueba.html')

def inicio(request):
    usuarioDos = {
        'nombre': 'Angel',
        'edad': 29
    }
    
    usuarioUno = {
        'nombre': 'Carlos',
        'edad': 15
    }
    
    data = {
        'usuarioUno': usuarioUno,
        'usuarioDos': usuarioDos
    }
    return render(request, 'index.html', data) ## SOLO SE ENVIAR UN OBJETO

def saludo_autor(request, autor_id):
    
    data = models.Autor.objects.get(id=autor_id)
    
    return render(request, 'saludo_autor.html', {'autor': data, 'prueba': True})

def lista_autores(request):
    data = models.Autor.objects.all()
    
    ## PARA TABLAS INTERMEDIA
    ##models.Autor.libros.filter(libros__titulo = "La biblia")
    ##models.Libro.objects.filter(autor__nombre = "Gabriel")
    
    ## PARA RELACION DIRECTA
    #models.Libro.objects.filter(id_autor = 1)
    
    ##PARA RELACIONAR LAS TABLAS CUANDO SE INSERTAN DATOS
    """
    autor_1 = {
        nombre = "Gabriel"
    }
    
    autor_2 = {
        nombre = "Garcia marquez"
    }
    
    models.Libro.objects.create(
        id = 1,
        autores = [autor_1, autor_2] 
        ##INGRESAMOS LOS ATRIBUTOS
    )
    """
    
    data_envio = {
        'autores': data,
        'nombre': "Angel"
    }
    
    return render(request, 'lista_autores.html', data_envio)