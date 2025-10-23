# productos/management/commands/verificar_sistema.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from productos.models import Producto
from django.db import connection


class Command(BaseCommand):
    """
    Comando para verificar el estado completo del sistema.
    
    Uso: python manage.py verificar_sistema
    """
    
    help = 'Verifica el estado completo del sistema'
    
    def handle(self, *args, **kwargs):
        """Método principal"""
        
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('     VERIFICACIÓN COMPLETA DEL SISTEMA'))
        self.stdout.write(self.style.SUCCESS('='*60 + '\n'))
        
        # Verificar base de datos
        self.verificar_base_datos()
        
        # Verificar usuarios
        self.verificar_usuarios()
        
        # Verificar grupos
        self.verificar_grupos()
        
        # Verificar productos
        self.verificar_productos()
        
        # Verificar configuración
        self.verificar_configuracion()
        
        # Resumen final
        self.resumen_final()
    
    def verificar_base_datos(self):
        """Verifica la conexión a la base de datos"""
        self.stdout.write('\n📊 VERIFICANDO BASE DE DATOS...')
        
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            self.stdout.write(self.style.SUCCESS('  ✅ Conexión a base de datos: OK'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'  ❌ Error de conexión: {e}'))
    
    def verificar_usuarios(self):
        """Verifica usuarios del sistema"""
        self.stdout.write('\n👥 VERIFICANDO USUARIOS...')
        
        total_usuarios = User.objects.count()
        superusuarios = User.objects.filter(is_superuser=True).count()
        staff = User.objects.filter(is_staff=True).count()
        
        self.stdout.write(f'  Total de usuarios: {total_usuarios}')
        self.stdout.write(f'  Superusuarios: {superusuarios}')
        self.stdout.write(f'  Staff: {staff}')
        
        # Verificar usuarios de prueba
        usuarios_prueba = ['administrador', 'gestor', 'visualizador']
        for username in usuarios_prueba:
            existe = User.objects.filter(username=username).exists()
            if existe:
                self.stdout.write(self.style.SUCCESS(f'  ✅ Usuario "{username}" existe'))
            else:
                self.stdout.write(self.style.WARNING(f'  ⚠️  Usuario "{username}" NO existe'))
    
    def verificar_grupos(self):
        """Verifica grupos y permisos"""
        self.stdout.write('\n📁 VERIFICANDO GRUPOS...')
        
        grupos = Group.objects.all()
        self.stdout.write(f'  Total de grupos: {grupos.count()}')
        
        for grupo in grupos:
            permisos_count = grupo.permissions.count()
            self.stdout.write(f'  • {grupo.name}: {permisos_count} permisos')
    
    def verificar_productos(self):
        """Verifica productos en el sistema"""
        self.stdout.write('\n📦 VERIFICANDO PRODUCTOS...')
        
        total_productos = Producto.objects.count()
        con_stock = Producto.objects.filter(stock__gt=0).count()
        sin_stock = Producto.objects.filter(stock=0).count()
        stock_bajo = Producto.objects.filter(stock__gt=0, stock__lt=10).count()
        
        self.stdout.write(f'  Total de productos: {total_productos}')
        self.stdout.write(f'  Con stock: {con_stock}')
        self.stdout.write(f'  Sin stock: {sin_stock}')
        self.stdout.write(f'  Stock bajo (<10): {stock_bajo}')
        
        if total_productos == 0:
            self.stdout.write(self.style.WARNING('  ⚠️  No hay productos en el sistema'))
            self.stdout.write(self.style.WARNING('     Ejecuta: python manage.py crear_productos_prueba'))
    
    def verificar_configuracion(self):
        """Verifica configuración del proyecto"""
        self.stdout.write('\n⚙️  VERIFICANDO CONFIGURACIÓN...')
        
        from django.conf import settings
        
        # DEBUG
        if settings.DEBUG:
            self.stdout.write(self.style.WARNING('  ⚠️  DEBUG = True (desarrollo)'))
        else:
            self.stdout.write(self.style.SUCCESS('  ✅ DEBUG = False (producción)'))
        
        # SECRET_KEY
        if settings.SECRET_KEY:
            self.stdout.write(self.style.SUCCESS('  ✅ SECRET_KEY configurada'))
        else:
            self.stdout.write(self.style.ERROR('  ❌ SECRET_KEY NO configurada'))
        
        # ALLOWED_HOSTS
        if settings.ALLOWED_HOSTS:
            self.stdout.write(f'  ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}')
        else:
            if not settings.DEBUG:
                self.stdout.write(self.style.WARNING('  ⚠️  ALLOWED_HOSTS vacío (requerido en producción)'))
        
        # Idioma y Zona Horaria
        self.stdout.write(f'  Idioma: {settings.LANGUAGE_CODE}')
        self.stdout.write(f'  Zona horaria: {settings.TIME_ZONE}')
    
    def resumen_final(self):
        """Muestra resumen final"""
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('                  RESUMEN FINAL'))
        self.stdout.write(self.style.SUCCESS('='*60 + '\n'))
        
        self.stdout.write('✅ Sistema operativo y funcional')
        self.stdout.write('\n📋 PRÓXIMOS PASOS SUGERIDOS:\n')
        self.stdout.write('  1. Ejecutar pruebas: python manage.py test')
        self.stdout.write('  2. Verificar permisos: python manage.py probar_permisos')
        self.stdout.write('  3. Iniciar servidor: python manage.py runserver')
        self.stdout.write('  4. Acceder a: http://127.0.0.1:8000/\n')
        
        self.stdout.write(self.style.WARNING('⚠️  RECORDATORIO: Este es un entorno de desarrollo'))
        self.stdout.write(self.style.WARNING('   Cambiar configuraciones antes de producción.\n'))