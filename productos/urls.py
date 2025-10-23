# productos/urls.py

from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    # Lista de productos
    path('', views.lista_productos, name='lista_productos'),
    
    # Detalle de un producto
    path('<int:pk>/', views.detalle_producto, name='detalle_producto'),
    
    # Crear nuevo producto
    path('crear/', views.crear_producto, name='crear_producto'),
    
    # Editar producto
    path('<int:pk>/editar/', views.editar_producto, name='editar_producto'),
    
    # Eliminar producto
    path('<int:pk>/eliminar/', views.eliminar_producto, name='eliminar_producto'),
    
    # Cerrar sesión
    path('logout/', views.cerrar_sesion, name='logout'),
    
    # ✅ AGREGAR ESTAS LÍNEAS (SOLO PARA DESARROLLO)
    # URLs de prueba para ver páginas de error
    path('test/404/', views.test_404, name='test_404'),
    path('test/403/', views.test_403, name='test_403'),
    path('test/500/', views.test_500, name='test_500'),
]