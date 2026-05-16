from django.urls import path
from .views import *

urlpatterns=[
    path('', Productos_index, name= 'productos_index'),
    path('crear', Crear_Producto, name= 'crear_producto'),
    path('actualizar/<int:id>', Update_Producto, name= 'update_producto'),
    path('eliminar/<int:id>', Delete_Producto, name= 'delete_producto'),
]