from django.urls import path
from .views import *

urlpatterns=[
    path('', Inicio, name='inicio'),
    path('signup/', Signup, name='signup'),
    path('login/',Login, name='login'),
    path('logout/', Logout, name='logout'),
    path('miscompras/', Miscompras, name='MisCompras'),
    path('<int:id>/', Producto, name='producto')
]