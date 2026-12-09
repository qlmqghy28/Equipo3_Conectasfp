from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')


def sesion(request):
    mensaje = ''

    if request.method == 'POST':
        correo = request.POST.get('correo')
        contrasena = request.POST.get('contrasena')

        if correo and contrasena:
            mensaje = 'Datos recibidos correctamente'
            
    return render(request, 'sesion.html', {'mensaje': mensaje})
def consultar(request):
    return render(request, 'vacantes.html')
def buscar(request):
    return render(request, 'buscar.html')

def postular(request):
    mensaje = ''
    todas_vacantes = obtener_vacantes(request)

    if request.method == 'POST':
        persona = {
            'nombre': request.POST.get('nombre'),
            'correo': request.POST.get('correo'),
            'telefono': request.POST.get('telefono'),
            'vacante': request.POST.get('vacante'),
        }

        postulaciones = request.session.get('postulaciones', [])
        postulaciones.append(persona)

        request.session['postulaciones'] = postulaciones

        print('Los datos de la postulación son:')
        print('Nombre: ', persona['nombre'])
        print('Correo: ', persona['correo'])
        print('Telefono: ', persona['telefono'])
        print('Vacante: ', persona['vacante'])

        mensaje = '¡Tu postulación fue enviada correctamente!'

    return render(request, 'postular.html', {
        'mensaje': mensaje,
        'vacantes': todas_vacantes
    })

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

def postulaciones(request):
    return render(request, 'postulaciones.html')