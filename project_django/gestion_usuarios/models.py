import uuid
from django.db import models

# Create your models here.
class Usuario(models.Model):
    nombre = models.CharField(max_length=80)
    observaciones = models.TextField(blank=True, help_text="Observaciones del usuarios")
    fecha_nacimiento = models.DateField()
    hora_creacion = models.TimeField(auto_now_add=True)
    creado_exacto = models.DateTimeField(auto_now_add=True)
    actualizado_exacto = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)
    confirmado = models.BooleanField(null=True, blank=True) ## Vacio, Nulo, Verdadero, Falso
    email = models.EmailField()
    url = models.URLField()
    uuild_public = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    id = models.AutoField(primary_key=True) ## Por defecto Django lo genera
    formateado = models.JSONField(default=dict, blank=True)  
    archivo = models.FileField(upload_to='documentos/', null=True, blank=True)
    
    def __str__(self):
        return f"Persona: {self.nombre}"
    
class Producto(models.Model):
    stock = models.IntegerField(default=0, help_text="Cantidad disponible")
    codigo_barras = models.BigIntegerField(unique=True, db_index=True)
    garantia_meses = models.PositiveIntegerField()
    peso_kg = models.FloatField(null=True, blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return f"Producto: {self.codigo_barras}"
    
class Categoria(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    
    def __str__(self):
        return self.nombre
    
class Autor(models.Model):
    nombre = models.CharField(max_length=60)
    
    def __str__(self):
        return self.nombre
    
class Libro(models.Model):
    titulo = models.CharField(max_length=150)
    
    ## Crear relaciones
    ## En este caso de uno a muchos
    categoria = models.ForeignKey(
        Categoria, ## Le decimos a donde se va a relacionar
        on_delete=models.PROTECT,
        related_name="libros", ## Para acceder a los libros desde la categoria con 'libros'
        related_query_name="libro"
    )
    
    ## De muchos a muchos, un libro puede tener varios autores y un autor puede escribir varios libros
    autores = models.ManyToManyField(
        Autor,
        related_name="libros",
        db_table="libro_autor" ## Django por defecto crea una tabla intermedia con el nombre de las dos tablas relacionadas, pero podemos personalizarlo con db_table
    )
