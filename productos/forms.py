# productos/forms.py

from django import forms
from .models import Producto


class ProductoForm(forms.ModelForm):
    """
    Formulario para crear y editar productos.
    Usa Bootstrap para el styling de los campos.
    """
    
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock']
        
        # Añadir clases de Bootstrap a cada campo
        # form-control: clase principal de Bootstrap para inputs
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el nombre del producto',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,  # Altura del textarea
                'placeholder': 'Descripción detallada del producto (opcional)',
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',  # Permite decimales
                'min': '0.01',   # Valor mínimo
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',  # No permite negativos
            }),
        }
        
        # Etiquetas personalizadas para los campos
        labels = {
            'nombre': 'Nombre del Producto',
            'descripcion': 'Descripción',
            'precio': 'Precio (CLP)',
            'stock': 'Stock Disponible',
        }
        
        # Textos de ayuda que aparecen bajo cada campo
        help_texts = {
            'precio': 'Ingrese el precio en pesos chilenos.',
            'stock': 'Cantidad de unidades disponibles.',
        }