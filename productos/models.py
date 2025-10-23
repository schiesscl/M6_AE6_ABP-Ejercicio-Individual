# productos/models.py

# Importamos los módulos necesarios de Django
from decimal import Decimal
from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator
from django.urls import reverse


class Producto(models.Model):
    """
    Modelo que representa un producto en la tienda en línea.
    Gestiona la información de productos disponibles para la venta.
    """
    
    # ==================== CAMPOS DEL MODELO ====================
    
    # Campo: Nombre del producto
    # CharField: campo de texto con longitud limitada
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre del Producto",
        help_text="Ingrese el nombre del producto (máx. 200 caracteres)",
        db_index=True  # BUENA PRÁCTICA: Índice simple para búsquedas frecuentes
    )
    
    # Campo: Descripción del producto
    # TextField: campo de texto largo sin límite específico
    descripcion = models.TextField(
        blank=True,   # Permite vacío en formularios
        null=True,    # Permite NULL en la base de datos
        verbose_name="Descripción",
        help_text="Descripción detallada del producto (opcional)"
    )
    
    # Campo: Precio del producto
    # DecimalField: ideal para valores monetarios (evita errores de redondeo)
    precio = models.DecimalField(
        max_digits=10,        # Máximo 10 dígitos en total
        decimal_places=2,     # 2 decimales (ej: 12345678.90)
        validators=[MinValueValidator(Decimal('0.01'))],  # Precio mínimo
        verbose_name="Precio",
        help_text="Precio en pesos chilenos (CLP). Mínimo: $0.01"
    )
    
    # Campo: Stock disponible
    # IntegerField: almacena números enteros
    stock = models.IntegerField(
        default=0,    # Valor por defecto
        validators=[MinValueValidator(0)],  # No permite negativos
        verbose_name="Stock Disponible",
        help_text="Cantidad de unidades disponibles en inventario"
    )
    
    # Campo: Fecha de creación
    # DateTimeField: almacena fecha y hora
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,  # Se establece automáticamente al crear
        verbose_name="Fecha de Creación",
        help_text="Fecha y hora en que se creó el producto (automático)"
    )
    
    # Campo: Última actualización
    # DateTimeField: se actualiza automáticamente
    fecha_actualizacion = models.DateTimeField(
        auto_now=True,  # Se actualiza en cada guardado
        verbose_name="Última Actualización",
        help_text="Fecha y hora de la última modificación (automático)"
    )
    
    # ==================== METADATOS DEL MODELO ====================
    
    class Meta:
        """Clase Meta: define metadatos del modelo"""
        
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['nombre']  # Ordenamiento alfabético por nombre
        
        # Permisos personalizados adicionales a los predeterminados
        # Django crea automáticamente: add, change, delete, view
        permissions = [
            ("puede_ver_producto", "Puede ver productos"),
            ("puede_modificar_stock", "Puede modificar el stock de productos"),
            ("puede_ver_reportes", "Puede ver reportes de productos"),
        ]
        
        # BUENA PRÁCTICA: Solo UN índice compuesto para consultas frecuentes
        # Evitamos múltiples índices que ralentizan INSERT/UPDATE
        indexes = [
            # Índice compuesto para búsquedas por nombre y ordenar por fecha
            models.Index(
                fields=['nombre', '-fecha_creacion'], 
                name='idx_prod_nombre_fecha'
            ),
        ]
    
    # ==================== MÉTODOS DEL MODELO ====================
    
    def __str__(self):
        """
        Representación en texto del objeto.
        Usado en el admin, selectores, logs, etc.
        """
        return f"{self.nombre} - ${self.precio:,.0f}"
    
    def get_absolute_url(self):
        """
        Retorna la URL canónica del objeto.
        Django usa esto en varios lugares automáticamente.
        """
        return reverse('productos:detalle_producto', kwargs={'pk': self.pk})
    
    def esta_disponible(self):
        """
        Verifica si el producto tiene stock disponible.
        Retorna: True si stock > 0, False si stock = 0
        """
        return self.stock > 0
    
    # Configuración para mostrar en el admin como ícono
    esta_disponible.boolean = True
    esta_disponible.short_description = '¿Disponible?'
    
    def valor_inventario(self):
        """
        Calcula el valor total del inventario de este producto.
        Fórmula: precio × stock
        """
        return self.precio * self.stock
    
    def reducir_stock(self, cantidad):
        """
        Reduce el stock del producto.
        Retorna: True si exitoso, False si no hay suficiente stock
        """
        if self.stock >= cantidad:
            self.stock -= cantidad
            self.save()
            return True
        return False
    
    def aumentar_stock(self, cantidad):
        """Aumenta el stock del producto"""
        self.stock += cantidad
        self.save()
    
    def get_estado_stock(self):
        """
        Retorna el estado del stock en texto.
        Usado para mostrar badges con colores en templates.
        """
        if self.stock == 0:
            return "Sin Stock"
        elif self.stock < 10:
            return "Stock Bajo"
        else:
            return "Stock Normal"
    
    def get_precio_formateado(self):
        """Retorna el precio con formato chileno"""
        return f"${self.precio:,.0f}"