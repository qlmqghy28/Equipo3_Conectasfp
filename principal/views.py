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
    return render(request, 'postular.html')
def publicar(request):
    return render(request, 'publicar.html')
def postulaciones(request):
    return render(request, 'postulaciones.html')