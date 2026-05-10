from django.db import models

# Create your models here.
class Rol(models.Model):
    id = models.AutoField(primary_key=True)
    nombre_rol = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.nombre_rol
    
class Usuario(models.Model):
    id = models.AutoField(primary_key=True)
    email = models.EmailField(unique=True)
    clave = models.CharField(max_length=255)
    telefono = models.CharField(max_length=30)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    id_rol = models.ForeignKey(
        Rol,
        on_delete=models.CASCADE,
        default=1
    )
    def __str__(self):
        return self.email   