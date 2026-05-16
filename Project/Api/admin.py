from django.contrib import admin
from .models import Rol, Usuario
from Productos.models import Productos
# Register your models here.

admin.site.register(Usuario)
admin.site.register(Rol)
admin.site.register(Productos)