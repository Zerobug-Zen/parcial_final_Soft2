from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'categoria', 'precio', 'ver_imagen', 'fecha_creacion')
    search_fields = ('nombre', 'codigo')
    list_filter = ('categoria',)
    list_per_page = 10

    @admin.display(description='Imagen')
    def ver_imagen(self, obj):
        if obj.imagen:
            return mark_safe(f'<img src="{obj.imagen.url}" width="50" height="50" style="object-fit:cover;" />')
        return 'Sin imagen'
