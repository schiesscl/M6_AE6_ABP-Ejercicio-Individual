# productos/management/commands/crear_usuarios_prueba.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from productos.models import Producto


class Command(BaseCommand):
    """
    Comando personalizado para crear usuarios de prueba con diferentes permisos.
    
    Uso: python manage.py crear_usuarios_prueba
    """
    
    help = 'Crea usuarios de prueba con diferentes niveles de permisos'
    
    def handle(self, *args, **kwargs):
        """Método principal que ejecuta el comando"""
        
        self.stdout.write(self.style.WARNING('\n🔄 Iniciando creación de usuarios de prueba...\n'))
        
        # ==================== CREAR GRUPOS ====================
        
        self.stdout.write('📁 Creando grupos...')
        
        # Grupo 1: Administradores (permisos completos)
        grupo_admin, created = Group.objects.get_or_create(
            name='Administradores'
        )
        if created:
            self.stdout.write(self.style.SUCCESS('  ✅ Grupo "Administradores" creado'))
        else:
            self.stdout.write(self.style.WARNING('  ⚠️  Grupo "Administradores" ya existe'))
        
        # Grupo 2: Gestores (pueden crear, editar, ver)
        grupo_gestores, created = Group.objects.get_or_create(
            name='Gestores de Productos'
        )
        if created:
            self.stdout.write(self.style.SUCCESS('  ✅ Grupo "Gestores de Productos" creado'))
        else:
            self.stdout.write(self.style.WARNING('  ⚠️  Grupo "Gestores de Productos" ya existe'))
        
        # Grupo 3: Visualizadores (solo ver)
        grupo_visualizadores, created = Group.objects.get_or_create(
            name='Visualizadores'
        )
        if created:
            self.stdout.write(self.style.SUCCESS('  ✅ Grupo "Visualizadores" creado'))
        else:
            self.stdout.write(self.style.WARNING('  ⚠️  Grupo "Visualizadores" ya existe'))
        
        # ==================== ASIGNAR PERMISOS A GRUPOS ====================
        
        self.stdout.write('\n🔐 Asignando permisos a grupos...')
        
        # Obtener ContentType del modelo Producto
        content_type = ContentType.objects.get_for_model(Producto)
        
        # Permisos de Django (estándar)
        perm_add = Permission.objects.get(codename='add_producto', content_type=content_type)
        perm_change = Permission.objects.get(codename='change_producto', content_type=content_type)
        perm_delete = Permission.objects.get(codename='delete_producto', content_type=content_type)
        perm_view = Permission.objects.get(codename='view_producto', content_type=content_type)
        
        # Permisos personalizados
        perm_ver = Permission.objects.get(codename='puede_ver_producto', content_type=content_type)
        perm_stock = Permission.objects.get(codename='puede_modificar_stock', content_type=content_type)
        perm_reportes = Permission.objects.get(codename='puede_ver_reportes', content_type=content_type)
        
        # Grupo Administradores: TODOS los permisos
        grupo_admin.permissions.set([
            perm_add, perm_change, perm_delete, perm_view,
            perm_ver, perm_stock, perm_reportes
        ])
        self.stdout.write(self.style.SUCCESS('  ✅ Permisos completos asignados a "Administradores"'))
        
        # Grupo Gestores: crear, editar, ver, modificar stock
        grupo_gestores.permissions.set([
            perm_add, perm_change, perm_view,
            perm_ver, perm_stock
        ])
        self.stdout.write(self.style.SUCCESS('  ✅ Permisos de gestión asignados a "Gestores de Productos"'))
        
        # Grupo Visualizadores: solo ver
        grupo_visualizadores.permissions.set([
            perm_view, perm_ver
        ])
        self.stdout.write(self.style.SUCCESS('  ✅ Permisos de visualización asignados a "Visualizadores"'))
        
        # ==================== CREAR USUARIOS ====================
        
        self.stdout.write('\n👥 Creando usuarios...')
        
        # Usuario 1: Administrador
        if User.objects.filter(username='administrador').exists():
            self.stdout.write(self.style.WARNING('  ⚠️  Usuario "administrador" ya existe'))
            usuario_admin = User.objects.get(username='administrador')
        else:
            usuario_admin = User.objects.create_user(
                username='administrador',
                email='admin@tienda.cl',
                password='Admin2024!',
                first_name='Carlos',
                last_name='Administrador',
                is_staff=True,  # Puede acceder al admin
                is_active=True
            )
            usuario_admin.groups.add(grupo_admin)
            self.stdout.write(self.style.SUCCESS('  ✅ Usuario "administrador" creado'))
            self.stdout.write(self.style.SUCCESS('     👤 Username: administrador'))
            self.stdout.write(self.style.SUCCESS('     🔑 Password: Admin2024!'))
        
        # Usuario 2: Gestor
        if User.objects.filter(username='gestor').exists():
            self.stdout.write(self.style.WARNING('  ⚠️  Usuario "gestor" ya existe'))
            usuario_gestor = User.objects.get(username='gestor')
        else:
            usuario_gestor = User.objects.create_user(
                username='gestor',
                email='gestor@tienda.cl',
                password='Gestor2024!',
                first_name='María',
                last_name='Gestora',
                is_staff=True,  # Puede acceder al admin
                is_active=True
            )
            usuario_gestor.groups.add(grupo_gestores)
            self.stdout.write(self.style.SUCCESS('  ✅ Usuario "gestor" creado'))
            self.stdout.write(self.style.SUCCESS('     👤 Username: gestor'))
            self.stdout.write(self.style.SUCCESS('     🔑 Password: Gestor2024!'))
        
        # Usuario 3: Visualizador
        if User.objects.filter(username='visualizador').exists():
            self.stdout.write(self.style.WARNING('  ⚠️  Usuario "visualizador" ya existe'))
            usuario_visualizador = User.objects.get(username='visualizador')
        else:
            usuario_visualizador = User.objects.create_user(
                username='visualizador',
                email='visualizador@tienda.cl',
                password='Visual2024!',
                first_name='Juan',
                last_name='Visualizador',
                is_staff=True,  # Puede acceder al admin
                is_active=True
            )
            usuario_visualizador.groups.add(grupo_visualizadores)
            self.stdout.write(self.style.SUCCESS('  ✅ Usuario "visualizador" creado'))
            self.stdout.write(self.style.SUCCESS('     👤 Username: visualizador'))
            self.stdout.write(self.style.SUCCESS('     🔑 Password: Visual2024!'))
        
        # ==================== RESUMEN ====================
        
        self.stdout.write(self.style.SUCCESS('\n✅ ¡Proceso completado exitosamente!\n'))
        
        self.stdout.write(self.style.SUCCESS('═══════════════════════════════════════════════'))
        self.stdout.write(self.style.SUCCESS('            USUARIOS DE PRUEBA CREADOS          '))
        self.stdout.write(self.style.SUCCESS('═══════════════════════════════════════════════\n'))
        
        self.stdout.write('📋 RESUMEN DE USUARIOS:\n')
        
        # Tabla de usuarios
        self.stdout.write('┌─────────────────┬────────────────┬─────────────────────────────┐')
        self.stdout.write('│ Usuario         │ Password       │ Permisos                    │')
        self.stdout.write('├─────────────────┼────────────────┼─────────────────────────────┤')
        self.stdout.write('│ administrador   │ Admin2024!     │ ✅ Todos (CRUD completo)    │')
        self.stdout.write('├─────────────────┼────────────────┼─────────────────────────────┤')
        self.stdout.write('│ gestor          │ Gestor2024!    │ ⚠️  Crear, Editar, Ver      │')
        self.stdout.write('├─────────────────┼────────────────┼─────────────────────────────┤')
        self.stdout.write('│ visualizador    │ Visual2024!    │ 👁️  Solo Ver                │')
        self.stdout.write('└─────────────────┴────────────────┴─────────────────────────────┘\n')
        
        self.stdout.write('🔗 URLs para probar:')
        self.stdout.write('   • Frontend:  http://127.0.0.1:8000/')
        self.stdout.write('   • Admin:     http://127.0.0.1:8000/admin/\n')
        
        self.stdout.write(self.style.WARNING('⚠️  IMPORTANTE: Estos usuarios son solo para desarrollo.'))
        self.stdout.write(self.style.WARNING('   NO usar estas contraseñas en producción.\n'))