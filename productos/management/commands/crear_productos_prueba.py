# productos/management/commands/crear_productos_prueba.py

from django.core.management.base import BaseCommand
from productos.models import Producto
from decimal import Decimal


class Command(BaseCommand):
    """
    Comando para crear productos de prueba en la base de datos.
    
    Uso: python manage.py crear_productos_prueba
    """
    
    help = 'Crea productos de prueba en la base de datos'
    
    def handle(self, *args, **kwargs):
        """Método principal que ejecuta el comando"""
        
        self.stdout.write(self.style.WARNING('\n🔄 Creando productos de prueba...\n'))
        
        # Lista de productos de prueba
        productos_data = [
            {
                "nombre": "Laptop HP Pavilion",
                "descripcion": "Laptop HP Pavilion 15.6 pulgadas, Intel Core i5, 8GB RAM, 256GB SSD",
                "precio": Decimal("599990"),
                "stock": 15
            },
            {
                "nombre": "Mouse Logitech M280",
                "descripcion": "Mouse inalámbrico Logitech M280, conexión USB, batería de larga duración",
                "precio": Decimal("12990"),
                "stock": 50
            },
            {
                "nombre": "Teclado Mecánico RGB",
                "descripcion": "Teclado mecánico gaming con iluminación RGB, switches azules",
                "precio": Decimal("45990"),
                "stock": 8
            },
            {
                "nombre": "Monitor Samsung 24 pulgadas",
                "descripcion": "Monitor LED 24 pulgadas Full HD 1920x1080, HDMI, VGA",
                "precio": Decimal("129990"),
                "stock": 0  # Sin stock para probar el badge rojo
            },
            {
                "nombre": "Audífonos Sony WH-1000XM4",
                "descripcion": "Audífonos bluetooth con cancelación de ruido activa, 30 horas de batería",
                "precio": Decimal("89990"),
                "stock": 25
            },
            {
                "nombre": "Webcam Logitech C920",
                "descripcion": "Webcam Full HD 1080p con micrófono estéreo integrado",
                "precio": Decimal("79990"),
                "stock": 12
            },
            {
                "nombre": "Disco Duro Externo 1TB",
                "descripcion": "Disco duro externo portátil 1TB USB 3.0, compatible con Windows y Mac",
                "precio": Decimal("49990"),
                "stock": 30
            },
            {
                "nombre": "Memoria RAM DDR4 16GB",
                "descripcion": "Memoria RAM DDR4 16GB 3200MHz para PC de escritorio",
                "precio": Decimal("54990"),
                "stock": 20
            },
            {
                "nombre": "Impresora HP DeskJet",
                "descripcion": "Impresora multifuncional HP DeskJet, imprime, escanea y copia",
                "precio": Decimal("89990"),
                "stock": 7  # Stock bajo para probar el badge amarillo
            },
            {
                "nombre": "Router WiFi TP-Link",
                "descripcion": "Router WiFi Dual Band AC1200, 4 puertos LAN, cobertura para casas grandes",
                "precio": Decimal("39990"),
                "stock": 18
            },
        ]
        
        # Contador de productos creados
        creados = 0
        actualizados = 0
        
        # Crear cada producto
        for prod_data in productos_data:
            producto, created = Producto.objects.get_or_create(
                nombre=prod_data['nombre'],
                defaults={
                    'descripcion': prod_data['descripcion'],
                    'precio': prod_data['precio'],
                    'stock': prod_data['stock']
                }
            )
            
            if created:
                creados += 1
                self.stdout.write(
                    self.style.SUCCESS(f'  ✅ Producto "{producto.nombre}" creado')
                )
            else:
                actualizados += 1
                self.stdout.write(
                    self.style.WARNING(f'  ⚠️  Producto "{producto.nombre}" ya existe')
                )
        
        # Resumen
        self.stdout.write(self.style.SUCCESS('\n═══════════════════════════════════════════════'))
        self.stdout.write(self.style.SUCCESS('              RESUMEN DE PRODUCTOS              '))
        self.stdout.write(self.style.SUCCESS('═══════════════════════════════════════════════\n'))
        
        self.stdout.write(f'✅ Productos creados: {creados}')
        self.stdout.write(f'⚠️  Productos que ya existían: {actualizados}')
        self.stdout.write(f'📦 Total de productos en base de datos: {Producto.objects.count()}\n')
        
        self.stdout.write('🔗 Ver productos en:')
        self.stdout.write('   • Frontend:  http://127.0.0.1:8000/productos/')
        self.stdout.write('   • Admin:     http://127.0.0.1:8000/admin/productos/producto/\n')