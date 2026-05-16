from django.db import models

# Create your models here.
class Productos(models.Model):
    id=models.AutoField(primary_key=True)
    nombre=models.CharField()
    precio=models.IntegerField()
    imagen = models.ImageField(upload_to='productos/',default='productos/default.png'   )
    stock=models.CharField()
    descripcion=models.TextField()
    def __str__(self):
        return self.nombre