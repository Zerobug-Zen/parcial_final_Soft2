from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Producto


def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'inventario/lista.html', {'productos': productos})


def comprar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'inventario/compra.html', {'producto': producto})
