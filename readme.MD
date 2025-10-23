# Sistema de Gestión de Productos - Django
## M6_AE6_ABP-Ejercicio-Individual
### Hans Schiess

Sistema completo de gestión de productos desarrollado con Django 5.2.7 y Bootstrap 5, creado como ejercicio individual del Módulo 6 de Talento Digital.

## 📋 Descripción

Este proyecto es una aplicación web que permite gestionar un catálogo de productos con funcionalidades CRUD completas (Crear, Leer, Actualizar, Eliminar). Incluye sistema de autenticación, control de permisos, paginación, búsqueda y una interfaz moderna y responsive.

## Características Principales

- **Gestión Completa de Productos**: CRUD con validaciones
- **Sistema de Autenticación**: Login/Logout integrado con Django Admin
- **Control de Permisos**: Usuarios con diferentes niveles de acceso
- **Búsqueda Avanzada**: Por nombre y descripción de productos
- **Paginación**: Visualización organizada del catálogo
- **Interfaz Responsive**: Diseño adaptable con Bootstrap 5
- **Páginas de Error Personalizadas**: 404, 403 y 500
- **Panel Administrativo**: Gestión completa desde Django Admin

## 🛠️ Tecnologías Utilizadas

- **Backend**: Python 3.x + Django 5.2.7
- **Frontend**: HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Base de Datos**: SQLite3
- **Idioma**: Español (es-CL)
- **Zona Horaria**: America/Santiago

## Requisitos

```txt
asgiref==3.8.1
Django==5.2.7
sqlparse==0.5.3
tzdata==2024.2
```

## Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/schiesscl/M6_AE6_ABP-Ejercicio-Individual.git
cd M6_AE6_ABP-Ejercicio-Individual
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

### 3. Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Realizar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear usuarios de prueba (opcional)

```bash
python manage.py crear_usuarios_prueba
```

Este comando crea:
- **Superusuario**: admin / admin123 (acceso total)
- **Editor**: editor / editor123 (crear, editar, ver)
- **Visor**: visor / visor123 (solo ver)

### 7. Crear productos de prueba (opcional)

```bash
python manage.py crear_productos_prueba
```

### 8. Ejecutar servidor de desarrollo

```bash
python manage.py runserver
```

El proyecto estará disponible en: `http://127.0.0.1:8000/`

## Estructura del Proyecto

```
M6_AE6_ABP-Ejercicio-Individual/
├── config/                      # Configuración principal del proyecto
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py             # Configuraciones de Django
│   ├── urls.py                 # URLs principales
│   └── wsgi.py
├── productos/                   # Aplicación de productos
│   ├── management/
│   │   └── commands/           # Comandos personalizados
│   │       ├── crear_productos_prueba.py
│   │       ├── crear_usuarios_prueba.py
│   │       └── verificar_sistema.py
│   ├── migrations/             # Migraciones de base de datos
│   ├── templates/              # Plantillas HTML
│   │   ├── base.html
│   │   ├── productos/
│   │   └── errors/
│   ├── __init__.py
│   ├── admin.py               # Configuración del admin
│   ├── apps.py
│   ├── forms.py               # Formularios
│   ├── models.py              # Modelos de datos
│   ├── urls.py                # URLs de la app
│   └── views.py               # Vistas
├── templates/                  # Templates globales
│   ├── 403.html
│   ├── 404.html
│   └── 500.html
├── db.sqlite3                 # Base de datos SQLite
├── manage.py                  # Script de gestión de Django
├── requirements.txt           # Dependencias del proyecto
└── readme.MD                  # Este archivo
```

## Funcionalidades Detalladas

### Para Usuarios No Autenticados
- ✅ Ver catálogo de productos
- ✅ Buscar productos
- ✅ Ver detalles de productos
- ✅ Navegación con paginación

### Para Usuarios Autenticados
- ✅ Todas las funcionalidades anteriores
- ✅ Crear nuevos productos
- ✅ Editar productos existentes
- ✅ Eliminar productos (según permisos)
- ✅ Acceso al panel administrativo

## Sistema de Permisos

El proyecto incluye permisos personalizados:

- `puede_ver_producto`: Ver información de productos
- `puede_modificar_stock`: Modificar inventario
- `puede_ver_reportes`: Acceder a reportes

## URLs Principales

- **Inicio**: `/productos/`
- **Detalle de producto**: `/productos/<id>/`
- **Crear producto**: `/productos/crear/`
- **Editar producto**: `/productos/<id>/editar/`
- **Eliminar producto**: `/productos/<id>/eliminar/`
- **Panel Admin**: `/admin/`
- **Cerrar sesión**: `/productos/logout/`

## Comandos de Gestión Personalizados

### Verificar estado del sistema
```bash
python manage.py verificar_sistema
```

### Crear usuarios de prueba
```bash
python manage.py crear_usuarios_prueba
```

### Crear productos de prueba
```bash
python manage.py crear_productos_prueba
```

## Diseño y UI

- **Framework CSS**: Bootstrap 5.3.0
- **Iconos**: Bootstrap Icons 1.11.0
- **Paleta de colores**: Tema oscuro con acentos en azul
- **Responsive**: Adaptado para móviles, tablets y escritorio
- **Mensajes Flash**: Feedback visual con Bootstrap Alerts

## Configuración Importante

En `config/settings.py`:

```python
# Modo de desarrollo
DEBUG = False  # Cambiar a True para desarrollo

# Hosts permitidos
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# Idioma y zona horaria
LANGUAGE_CODE = 'es'
TIME_ZONE = 'America/Santiago'
```

## Páginas de Error Personalizadas

El proyecto incluye templates personalizados para:
- **404**: Página no encontrada
- **403**: Acceso denegado
- **500**: Error del servidor

## Modelo de Datos - Producto

```python
class Producto(models.Model):
    codigo = CharField(max_length=50, unique=True)
    nombre = CharField(max_length=200)
    descripcion = TextField
    precio = DecimalField(max_digits=10, decimal_places=2)
    stock = IntegerField
    categoria = CharField(max_length=100)
    activo = BooleanField(default=True)
    fecha_creacion = DateTimeField(auto_now_add=True)
    fecha_actualizacion = DateTimeField(auto_now=True)
```

## Consideraciones de Seguridad

**Importante para producción**:
- Cambiar `SECRET_KEY` en settings.py
- Establecer `DEBUG = False`
- Configurar `ALLOWED_HOSTS` apropiadamente
- Usar base de datos PostgreSQL/MySQL
- Implementar HTTPS
- Configurar archivos estáticos con `collectstatic`

## Autor

**schiesscl**
- GitHub: [@schiesscl](https://github.com/schiesscl)

## Contexto Académico

Este proyecto fue desarrollado como ejercicio individual para el **Módulo 6** del programa **Talento Digital**, enfocado en el desarrollo web con Django.

## Licencia

Este proyecto es de uso educativo.
