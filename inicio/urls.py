from django.urls import path
from . import views

app_name = 'inicio'

urlpatterns = [
    # INICIO
    path('', views.home, name='home'),

    # MENÚ 1: COLEGIO
    path('enfoque-institucional/mision-y-vision/', views.mision_vision, name='mision_vision'),
    path('enfoque-institucional/himno/', views.himno, name='himno'),
    path('enfoque-institucional/manual-de-convivencia/', views.manual_convivencia, name='manual_convivencia'),
    path('enfoque-institucional/simbolos/', views.simbolos, name='simbolos'),
    path('enfoque-institucional/politicas/', views.politicas, name='politicas'),
    path('enfoque-institucional/experiencias/', views.experiencias, name='experiencias'),
    path('enfoque-institucional/modelo-pedagogico/', views.modelo_pedagogico, name='modelo_pedagogico'),
    path('enfoque-institucional/nuestro-equipo-humano/', views.equipo_humano, name='equipo_humano'), # Ruta simplificada
    path('enfoque-institucional/certificaciones/', views.certificaciones, name='certificaciones'),
    path('enfoque-institucional/infraestructura/', views.infraestructura, name='infraestructura'),
    path('enfoque-institucional/admision/', views.proceso_admision, name='proceso_admision'),

    # MENÚ 2: MUNDO ACADÉMICO
    path('academico/direccion-general/', views.direccion_general, name='direccion_general'),
    path('academico/preescolar/', views.preescolar, name='preescolar'), # Rutas simplificadas
    path('academico/primaria/', views.primaria, name='primaria'),
    path('academico/bachillerato/', views.bachillerato, name='bachillerato'),
    path('academico/cuadros-de-honor/', views.cuadros_honor, name='cuadros_honor'),

    # MENÚ 3: VIDA ESTUDIANTIL
    path('vida-estudiantil/perfil-alumno/', views.perfil_alumno, name='perfil_alumno'),
    path('vida-estudiantil/plataformas-virtuales/', views.plataformas_virtuales, name='plataformas_virtuales'),
    path('vida-estudiantil/galeria/', views.galeria, name='galeria'),

    # MENÚ 4: SERVICIOS
    path('servicios/psicologia/', views.psicologia, name='psicologia'),
    path('servicios/enfermeria/', views.enfermeria, name='enfermeria'),
    path('servicios/fonoaudiologia/', views.fonoaudiologia, name='fonoaudiologia'),
    path('servicios/pagos-virtuales/', views.pagos_virtuales, name='pagos_virtuales'),
    path('servicios/menu-escolar/', views.menu_escolar, name='menu_escolar'),

    # MENÚ 5: CONTACTO
    path('contacto/', views.contacto, name='contacto'),
]