from django.shortcuts import render
from django.db.models import Case, When, Value, IntegerField
from .models import Certificacion, Instalacion, IntegranteEquipo, MisionVision, Himno, ManualConvivencia

# --- INICIO ---
def home(request):
    return render(request, 'inicio/index.html')

# --- MENÚ 1: COLEGIO ---
# def mision_vision(request):
#     return render(request, 'inicio/seccion_base.html', {'titulo': 'Misión y Visión'})

def simbolos(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Nuestros Símbolos'})

def politicas(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Políticas'})

def experiencias(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Experiencias'})

def modelo_pedagogico(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Modelo Pedagógico'})

def proceso_admision(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Proceso de Admisión'})

# --- MENÚ 2: MUNDO ACADÉMICO ---
def direccion_general(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Dirección General'})

def preescolar(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Nivel Preescolar'})

def primaria(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Nivel Primaria'})

def bachillerato(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Nivel Bachillerato'})

def cuadros_honor(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Cuadros de Honor'})

# --- MENÚ 3: VIDA ESTUDIANTIL ---
def perfil_alumno(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Perfil del Alumno'})

def plataformas_virtuales(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Plataformas Virtuales'})

def galeria(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Galería de Videos y Fotos'})

# --- MENÚ 4: SERVICIOS ---
def psicologia(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Departamento de Psicología'})

def enfermeria(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Enfermería'})

def fonoaudiologia(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Fonoaudiología'})

def pagos_virtuales(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Pagos Virtuales'})

def menu_escolar(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Menú Escolar'})

# --- MENÚ 5: CONTACTO ---
def contacto(request):
    return render(request, 'inicio/seccion_base.html', {'titulo': 'Contacto'})


# EXTRAER DATOS DE LA BD
def mision_vision(request):
    # Obtenemos el primer (y único) registro. Si no existe, devolvemos None.
    contenido = MisionVision.objects.first()

    titulo_pagina = contenido.titulo if contenido else 'Mission and Vision'
    
    contexto = {
        'titulo': titulo_pagina,
        'contenido': contenido
    }
    # Asegúrate de crear este archivo HTML en el siguiente paso
    return render(request, 'inicio/mision_vision.html', contexto)

def himno(request):
    contenido = Himno.objects.first()
    titulo_pagina = contenido.titulo if contenido else 'Himno Institucional'
    
    contexto = {
        'titulo': titulo_pagina,
        'contenido': contenido
    }
    return render(request, 'inicio/himno.html', contexto)

def manual_convivencia(request):
    contenido = ManualConvivencia.objects.first()
    titulo_pagina = contenido.titulo if contenido else 'Manual de Convivencia'
    
    contexto = {
        'titulo': titulo_pagina,
        'contenido': contenido
    }
    return render(request, 'inicio/manual_convivencia.html', contexto)

def equipo_humano(request):
    # Le asignamos un "peso" numérico oculto a cada categoría para forzar su orden general.
    # Luego, usamos tu campo 'orden' (1, 2, 3...) para acomodarlos dentro de su grupo.
    integrantes = IntegranteEquipo.objects.annotate(
        orden_categoria=Case(
            When(categoria='DIR', then=Value(1)), # Directivos de primero
            When(categoria='DOC', then=Value(2)), # Docentes de segundo
            When(categoria='ADM', then=Value(3)), # Administrativos de tercero
            When(categoria='SER', then=Value(4)), # Servicios de cuarto
            default=Value(5),
            output_field=IntegerField(),
        )
    ).order_by('orden_categoria', 'orden') # Ordenamos por el peso de la categoría, y luego por tu número de orden
    
    contexto = {
        'titulo': 'Nuestro Equipo Humano',
        'integrantes': integrantes,
    }
    return render(request, 'inicio/equipo_humano.html', contexto)

def certificaciones(request):
    # Traemos todas las certificaciones, el modelo ya las ordena por el campo 'orden'
    lista_certificaciones = Certificacion.objects.all()
    
    contexto = {
        'titulo': 'Certificaciones y Membresías',
        'certificaciones': lista_certificaciones,
    }
    return render(request, 'inicio/certificaciones.html', contexto)

def infraestructura(request):
    # Traemos todas las instalaciones ordenadas según el número que pongas en el admin
    instalaciones = Instalacion.objects.all()
    
    contexto = {
        'titulo': 'Nuestra Infraestructura',
        'instalaciones': instalaciones,
    }
    return render(request, 'inicio/infraestructura.html', contexto)