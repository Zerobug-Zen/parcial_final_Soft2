from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from inventario import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.lista_productos, name='lista_productos'),
    path('comprar/<int:producto_id>/', views.comprar_producto, name='comprar_producto'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
