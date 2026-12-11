from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def sesion(request):
    if request.method == 'POST':
        correo = request.POST.get('correo')
        contrasena = request.POST.get('contrasena')

        print('Los datos de inicio de sesión son:')
        print('Correo: ', correo)
        print('Contraseña: ', contrasena)

    return render(request, 'sesion.html')

def consultar(request):
    return render(request, 'vacantes.html')

def buscar(request):
    if request.method == 'GET':
        puesto = request.GET.get('puesto')
        horario = request.GET.get('horario')

        print('Los datos de búsqueda son:')
        print('Puesto: ', puesto)
        print('Horario: ', horario)

    return render(request, 'buscar.html')

def postulaciones(request):
    return render(request, 'postulaciones.html')

def postular(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        vacante = request.POST.get('vacante')

        print('Los datos de la postulación son:')
        print('Nombre: ', nombre)
        print('Correo: ', correo)
        print('Telefono: ', telefono)
        print('Vacante: ', vacante)

    return render(request, 'postular.html')

def publicar(request):
    if request.method == 'POST':
        puesto = request.POST.get('puesto')
        horario = request.POST.get('horario')
        sueldo = request.POST.get('sueldo')
        requisitos = request.POST.get('requisitos')

        print('Los datos de la vacante son: ')
        print('Puesto: ', puesto)
        print('Horario: ', horario)
        print('Sueldo: ', sueldo)
        print('Requisitos: ', requisitos)

    return render(request, 'publicar.html')