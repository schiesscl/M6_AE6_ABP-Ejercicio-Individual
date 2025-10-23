from django.contrib import admin
from django.utils.html import format_html
from .models import Producto
from decimal import Decimal


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Configuración personalizada del admin para el modelo Producto.
    """
    
    # ==================== LISTA DE PRODUCTOS ====================
    
    # Columnas visibles en la lista
    list_display = (
        'id',
        'nombre',
        'get_precio_formateado',
        'stock',
        'get_estado_stock',
        'esta_disponible',
        'fecha_creacion',
    )
    
    # Campos que son enlaces al detalle
    list_display_links = ('id', 'nombre')
    
    # Campos editables directamente desde la lista
    list_editable = ('stock',) 
    
    # Filtros en la barra lateral
    list_filter = (
        'fecha_creacion',
        'fecha_actualizacion',
    )
    
    # Campos de búsqueda
    search_fields = (
        'nombre',
        'descripcion',
    )
    
    # Navegación por fechas
    date_hierarchy = 'fecha_creacion'
    
    # Ordenamiento predeterminado (más recientes primero)
    ordering = ('-fecha_creacion',)
    
    # Productos por página
    list_per_page = 25
    
    # ==================== FORMULARIO DE EDICIÓN ====================
    
    # Campos de solo lectura
    readonly_fields = (
        'id',
        'fecha_creacion',
        'fecha_actualizacion',
        'mostrar_valor_inventario',  # Método personalizado
    )
    
    # Organización en secciones
    fieldsets = (
        ('📦 Información Básica', {
            'fields': (
                'id',
                'nombre',
                'descripcion',
            ),
            'description': 'Datos principales del producto',
        }),
        
        ('💰 Información Comercial', {
            'fields': (
                'precio',
                'stock',
                'mostrar_valor_inventario',
            ),
            'description': 'Datos relacionados con precio e inventario',
        }),
        
        ('🕒 Información del Sistema', {
            'classes': ('collapse',),  # Sección colapsada por defecto
            'fields': (
                'fecha_creacion',
                'fecha_actualizacion',
            ),
            'description': 'Información automática del sistema',
        }),
    )
    
    # ==================== ACCIONES PERSONALIZADAS ====================
    
    actions = [
        'marcar_sin_stock',
        'duplicar_productos',
        'aplicar_descuento_10',
    ]
    
    def marcar_sin_stock(self, request, queryset):
        """Establece el stock en 0 para productos seleccionados"""
        actualizados = queryset.update(stock=0)
        self.message_user(
            request,
            f'✅ {actualizados} producto(s) marcado(s) sin stock exitosamente.',
        )
    
    marcar_sin_stock.short_description = "Marcar como sin stock"
    
    def duplicar_productos(self, request, queryset):
        """Duplica los productos seleccionados"""
        duplicados = 0
        for producto in queryset:
            producto.pk = None  # Resetea el ID para crear un nuevo registro
            producto.nombre = f"{producto.nombre} (Copia)"
            producto.save()
            duplicados += 1
        
        self.message_user(
            request,
            f'✅ {duplicados} producto(s) duplicado(s) exitosamente.',
        )
    
    duplicar_productos.short_description = "📋 Duplicar productos seleccionados"
    
    def aplicar_descuento_10(self, request, queryset):
        """Aplica 10% de descuento a productos seleccionados"""
        actualizados = 0
        for producto in queryset:
            producto.precio = producto.precio * Decimal('0.90')  # 10% descuento
            producto.save()
            actualizados += 1
        
        self.message_user(
            request,
            f'✅ Descuento del 10% aplicado a {actualizados} producto(s).',
        )
    
    aplicar_descuento_10.short_description = "💸 Aplicar descuento del 10%"
    
    # ==================== MÉTODOS PERSONALIZADOS PARA EL ADMIN ====================
    
    def mostrar_valor_inventario(self, obj):
        """
        Muestra el valor total del inventario del producto.
        Usado en el formulario de edición como campo readonly.
        """
        if obj.pk:  # Solo si el objeto ya existe
            valor = obj.valor_inventario()
            return format_html(
                '<strong style="color: #28a745;">${:,.0f}</strong>',
                valor
            )
        return '-'
    
    mostrar_valor_inventario.short_description = 'Valor Total en Inventario'
    
    # ==================== PERMISOS ====================
    
    def has_delete_permission(self, request, obj=None):
        """
        Solo superusuarios pueden eliminar productos.
        Los demás usuarios verán el botón de eliminar deshabilitado.
        """
        return request.user.is_superuser

