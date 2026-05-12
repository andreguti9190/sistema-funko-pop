from urllib import request

from django.shortcuts import render
from django.contrib.auth.hashers import make_password, check_password
from django.shortcuts import render, redirect
from .forms import UsuarioForm
from .models import Usuario


def Inicio(request):
    return render(request, 'Inicio.html')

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
            if usuariodb.id_rol == 2:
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
def Producto(request, id):
    print(id)
    return render(request, 'Producto.html')
# Create your views here.
