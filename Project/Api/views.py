from urllib import request

from django.shortcuts import render
from django.contrib.auth.hashers import make_password, check_password
from django.shortcuts import render, redirect
from .forms import UsuarioForm
from .models import Usuario
from Productos.models import Productos


def Inicio(request):
    data = {}
    productos = Productos.objects.order_by('-id')[:3]
    data['productos'] = productos
    return render(request, 'Inicio.html',data)

def Catalogo(request):
    data = {}
    productos = Productos.objects.all()
    data['productos'] = productos
    return render(request, 'Catalogo.html',data)

def Signup(request):
    data = {}
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        data['form'] = form
        usuariodb = Usuario.objects.filter(
            email=request.POST['email']
        ).first()
        if usuariodb:
            data['error'] = 'Usuario ya se encuentra registrado'
        elif form.is_valid():
            usuario = form.save(commit=False)
            usuario.clave = make_password(
                form.cleaned_data['clave']
            )
            usuario.save()
            print(usuario)
            request.session['id'] = usuario.id
            request.session['rol'] = 'user'
            return redirect('inicio')
    else:
        data['form'] = UsuarioForm()
    return render(request, 'Signup.html', data)

def Login(request):
    data={}
    data['form']=UsuarioForm()
    if request.method=='POST':
        usuariodb = Usuario.objects.filter(email=request.POST['email']).first()
        if not usuariodb:
            data['error'] = 'Usuario no se encuentra registrado'
        elif not check_password(request.POST['clave'], usuariodb.clave):
            data['error'] = 'Contraseña incorrecta'
        else:
            request.session['id'] = usuariodb.id
            if usuariodb.id_rol.id == 2:
                request.session['rol'] = 'admin'
            else:
                request.session['rol'] = 'user'
            return redirect('inicio')
        return render(request, 'Login.html',data)
    return render(request, 'Login.html',data)

def Logout(request):
    request.session.flush()
    return redirect('login')

def Miscompras(request):
    return render(request, 'Miscompras.html')
# Create your views here.
