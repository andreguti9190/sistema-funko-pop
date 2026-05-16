from django.shortcuts import get_object_or_404, render, redirect
from .forms import *
from .models import *
# Create your views here.

def Productos_index(request):
    data={}
    if not request.session.get('rol')=='admin':
        return redirect('login')
    productos= Productos.objects.all()
    data['productos']=productos
    return render(request, 'Productos.html',data)

def Crear_Producto(request):
    data ={}
    if request.method == 'POST':
        form = ProductoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            return redirect('productos_index')
    else:
        form = ProductoForm()
    data['form']=form
    return render(request, 'Crear_Productos.html',data)
def Update_Producto(request, id):
    producto = get_object_or_404(Productos, id=id)

    if request.method == 'POST':
        print(request.POST)
        form = ProductoForm(
            request.POST,
            request.FILES,
            instance=producto
        )

        if form.is_valid():
            form.save()
            return redirect('productos_index')
    else:
        form = ProductoForm(instance=producto)

    return render(request, 'Update_Productos.html', {
        'form': form,
        'producto': producto
    })
    
def Delete_Producto(request, id):
    producto = get_object_or_404(Productos, id=id)
    producto.delete()
    return redirect('productos_index')