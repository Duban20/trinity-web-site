from django.contrib import admin
from .models import Certificacion, Instalacion, MisionVision, Himno, ManualConvivencia, IntegranteEquipo

@admin.register(MisionVision)
class MisionVisionAdmin(admin.ModelAdmin):
    # Esto evita que se puedan crear múltiples misiones/visiones.
    # Solo permite agregar si no existe ninguna.
    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)
    
@admin.register(Himno)
class HimnoAdmin(admin.ModelAdmin):
    # Igual que antes, limitamos para que solo haya un himno
    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)
    
@admin.register(ManualConvivencia)
class ManualConvivenciaAdmin(admin.ModelAdmin):
    # Restringimos a un solo manual
    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)
    
@admin.register(IntegranteEquipo)
class IntegranteEquipoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cargo', 'categoria', 'orden')
    list_editable = ('orden', 'categoria') # Permite editar rápido desde la lista
    list_filter = ('categoria',)           # Filtro lateral por categoría
    search_fields = ('nombre', 'cargo')

@admin.register(Certificacion)
class CertificacionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'orden')
    list_editable = ('orden',) # Para cambiar el orden rápidamente desde la lista
    search_fields = ('nombre',)

@admin.register(Instalacion)
class InstalacionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'orden')
    list_editable = ('orden',)
    search_fields = ('nombre',)