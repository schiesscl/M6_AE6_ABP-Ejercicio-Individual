from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.core.exceptions import PermissionDenied
from django.contrib.auth import logout
from django.http import Http404
from .models import Producto
from .forms import ProductoForm


def lista_productos(request):
    """
    Vista para mostrar la lista de productos.
    Incluye búsqueda y paginación.
    Accesible para TODOS los usuarios (autenticados y anónimos).
    """
    # Obtener parámetro de búsqueda desde la URL (?q=texto)
    query = request.GET.get('q', '')
    
    # Filtrar productos si hay búsqueda
    if query:
        productos_list = Producto.objects.filter(
            Q(nombre__icontains=query) | 
            Q(descripcion__icontains=query)
        ).order_by('-fecha_creacion')
    else:
        productos_list = Producto.objects.all().order_by('-fecha_creacion')
    
    # Paginación: 9 productos por página
    paginator = Paginator(productos_list, 9)
    page_number = request.GET.get('page')
    productos = paginator.get_page(page_number)
    
    # Contexto para el template
    context = {
        'productos': productos,
        'query': query,
        'total_productos': productos_list.count(),
    }
    
    return render(request, 'productos/lista_productos.html', context)


def detalle_producto(request, pk):
    """
    Vista para mostrar el detalle de un producto específico.
    Accesible para TODOS los usuarios.
    """
    producto = get_object_or_404(Producto, pk=pk)
    
    context = {
        'producto': producto,
    }
    
    return render(request, 'productos/detalle_producto.html', context)


@login_required(login_url='/admin/login/')
def crear_producto(request):
    """
    Vista para crear un nuevo producto.
    Requiere autenticación y permiso 'add_producto'.
    """
    # Verificar permisos manualmente para mensaje personalizado
    if not request.user.has_perm('productos.add_producto'):
        messages.error(
            request,
            'No tienes permisos para crear productos. '
            'Contacta al administrador si necesitas acceso.'
        )
        raise PermissionDenied
    
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        
        if form.is_valid():
            producto = form.save()
            messages.success(
                request, 
                f'Producto "{producto.nombre}" creado exitosamente.'
            )
            return redirect('productos:detalle_producto', pk=producto.pk)
        else:
            messages.error(
                request,
                'Por favor, corrige los errores en el formulario.'
            )
    else:
        form = ProductoForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Nuevo Producto',
        'boton_texto': 'Crear Producto',
    }
    
    return render(request, 'productos/form_producto.html', context)


@login_required(login_url='/admin/login/')
def editar_producto(request, pk):
    """
    Vista para editar un producto existente.
    Requiere autenticación y permiso 'change_producto'.
    """
    producto = get_object_or_404(Producto, pk=pk)
    
    # Verificar permisos manualmente para mensaje personalizado
    if not request.user.has_perm('productos.change_producto'):
        messages.error(
            request,
            f'No tienes permisos para editar el producto "{producto.nombre}". '
            'Solo puedes visualizar productos.'
        )
        raise PermissionDenied
    
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        
        if form.is_valid():
            form.save()
            messages.success(
                request, 
                f'Producto "{producto.nombre}" actualizado exitosamente.'
            )
            return redirect('productos:detalle_producto', pk=producto.pk)
        else:
            messages.error(
                request,
                'Por favor, corrige los errores en el formulario.'
            )
    else:
        form = ProductoForm(instance=producto)
    
    context = {
        'form': form,
        'producto': producto,
        'titulo': f'Editar Producto: {producto.nombre}',
        'boton_texto': 'Guardar Cambios',
    }
    
    return render(request, 'productos/form_producto.html', context)


@login_required(login_url='/admin/login/')
def eliminar_producto(request, pk):
    """
    Vista para eliminar un producto.
    Requiere autenticación y permiso 'delete_producto'.
    Normalmente solo superusuarios tienen este permiso.
    """
    producto = get_object_or_404(Producto, pk=pk)
    
    # Verificar permisos manualmente para mensaje personalizado
    if not request.user.has_perm('productos.delete_producto'):
        messages.error(
            request,
            f'No tienes permisos para eliminar el producto "{producto.nombre}". '
            'Solo los administradores pueden eliminar productos.'
        )
        raise PermissionDenied
    
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(
            request, 
            f'✅ Producto "{nombre}" eliminado exitosamente.'
        )
        return redirect('productos:lista_productos')
    
    context = {
        'producto': producto,
    }
    
    return render(request, 'productos/confirmar_eliminacion.html', context)


# ==================== VISTA DE LOGOUT ====================

def cerrar_sesion(request):
    """
    Vista para cerrar sesión del usuario.
    GET: Muestra página de confirmación
    POST: Cierra la sesión
    """
    if request.method == 'POST':
        logout(request)
        messages.success(
            request,
            '✅ Has cerrado sesión exitosamente. ¡Hasta pronto!'
        )
        return redirect('productos:lista_productos')
    
    # GET: Mostrar página de confirmación
    return render(request, 'productos/logout.html')


# ==================== VISTAS DE PRUEBA (SOLO DESARROLLO) ====================

def test_404(request):
    """
    Vista de prueba para ver la página 404 personalizada.
    Solo para desarrollo - ELIMINAR en producción.
    """
    raise Http404("Esta es una prueba del error 404")


def test_403(request):
    """
    Vista de prueba para ver la página 403 personalizada.
    Solo para desarrollo - ELIMINAR en producción.
    """
    from django.core.exceptions import PermissionDenied
    raise PermissionDenied("Esta es una prueba del error 403")


def test_500(request):
    """
    Vista de prueba para ver la página 500 personalizada.
    Solo para desarrollo - ELIMINAR en producción.
    """
    # Forzar un error dividiendo por cero
    resultado = 1 / 0
    return resultado
