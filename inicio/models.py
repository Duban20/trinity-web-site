from django.db import models

class MisionVision(models.Model):
    titulo = models.CharField(max_length=200, default="Misión y Visión")
    mision_texto = models.TextField(verbose_name="Texto de la Misión")
    vision_texto = models.TextField(verbose_name="Texto de la Visión")
    
    # Opcional: si quieres poder subir imágenes desde el panel
    # imagen_mision = models.ImageField(upload_to='mision_vision/', blank=True, null=True)
    
    class Meta:
        verbose_name = "Misión y Visión"
        verbose_name_plural = "Misión y Visión"

    def __str__(self):
        return self.titulo
    
class Himno(models.Model):
    titulo = models.CharField(max_length=200, default="Himno Institucional")
    letra = models.TextField(verbose_name="Letra del Himno", help_text="Puedes escribir estrofas y coros aquí. Los saltos de línea se respetarán.")
    url_video = models.URLField(verbose_name="Enlace de YouTube (Opcional)", blank=True, null=True, help_text="Ejemplo: https://www.youtube.com/watch?v=tu_codigo")

    class Meta:
        verbose_name = "Himno"
        verbose_name_plural = "Himno"

    def __str__(self):
        return self.titulo
    
class ManualConvivencia(models.Model):
    titulo = models.CharField(max_length=200, default="Manual de Convivencia")
    descripcion = models.TextField(verbose_name="Breve introducción", help_text="Ej: Conoce nuestros lineamientos y normas...", blank=True, null=True)
    archivo_pdf = models.FileField(upload_to='manuales/', verbose_name="Archivo PDF del Manual")

    class Meta:
        verbose_name = "Manual de Convivencia"
        verbose_name_plural = "Manual de Convivencia"

    def __str__(self):
        return self.titulo

class IntegranteEquipo(models.Model):
    # Categorías para organizar el equipo
    CATEGORIAS = [
        ('DIR', 'Directivos'),
        ('DOC', 'Docentes'),
        ('ADM', 'Administrativos'),
        ('SER', 'Servicios y Apoyo'),
    ]

    nombre = models.CharField(max_length=100)
    cargo = models.CharField(max_length=100)
    categoria = models.CharField(max_length=3, choices=CATEGORIAS, default='DOC')
    foto = models.ImageField(upload_to='equipo/', verbose_name="Foto de Perfil", null=True, blank=True)
    orden = models.PositiveIntegerField(default=0, help_text="Para decidir quién sale primero")

    class Meta:
        verbose_name = "Integrante del Equipo"
        verbose_name_plural = "Nuestro Equipo Humano"
        ordering = ['orden', 'nombre'] # Ordenar por el número de orden

    def __str__(self):
        return f"{self.nombre} - {self.cargo}"
    
class Certificacion(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre de la Certificación o Membresía")
    descripcion = models.TextField(verbose_name="Breve descripción", blank=True, null=True, help_text="¿De qué trata esta certificación?")
    logo = models.ImageField(upload_to='certificaciones/', verbose_name="Logo de la Institución")
    enlace = models.URLField(verbose_name="Enlace oficial (Opcional)", blank=True, null=True, help_text="Ej: https://www.cambridgeenglish.org/")
    orden = models.PositiveIntegerField(default=0, help_text="Orden en el que aparecerá en la página (1, 2, 3...)")

    class Meta:
        verbose_name = "Certificación o Membresía"
        verbose_name_plural = "Certificaciones y Membresías"
        ordering = ['orden', 'nombre'] # Aquí el orden simple sí funcionará perfecto porque no hay categorías

    def __str__(self):
        return self.nombre

class Instalacion(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre del espacio")
    descripcion = models.TextField(verbose_name="Descripción de la instalación", blank=True, null=True, help_text="Ej: Moderno laboratorio equipado con tecnología...")
    imagen = models.ImageField(upload_to='infraestructura/', verbose_name="Fotografía")
    orden = models.PositiveIntegerField(default=0, help_text="Orden en el que aparecerá (1, 2, 3...)")

    class Meta:
        verbose_name = "Instalación / Espacio"
        verbose_name_plural = "Nuestra Infraestructura"
        ordering = ['orden', 'nombre']

    def __str__(self):
        return self.nombre