from django import forms

from .models import Producto


class ProductoForm(forms.ModelForm):
    """Formulario ERP para creación y edición de productos en el catálogo."""

    class Meta:
        model = Producto
        fields = [
            'sku',
            'nombre',
            'categoria',
            'precio_unitario',
            'stock_actual',
            'lead_time_dias',
            'nivel_servicio_z',
            'activo',
        ]
        widgets = {
            'sku': forms.TextInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'placeholder': 'Ej. TPV-006',
                }
            ),
            'nombre': forms.TextInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'placeholder': 'Nombre comercial del equipo o insumo',
                }
            ),
            'categoria': forms.TextInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'placeholder': 'Ej. Terminales POS',
                }
            ),
            'precio_unitario': forms.NumberInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'step': '0.01',
                    'min': '0.01',
                }
            ),
            'stock_actual': forms.NumberInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'min': '0',
                }
            ),
            'lead_time_dias': forms.NumberInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'min': '1',
                }
            ),
            'nivel_servicio_z': forms.NumberInput(
                attrs={
                    'class': 'w-full rounded border border-[#CED4DA] px-3 py-2 text-xs focus:outline-none focus:border-[#714B67]',
                    'step': '0.01',
                    'min': '0',
                }
            ),
            'activo': forms.CheckboxInput(
                attrs={
                    'class': 'rounded border-[#CED4DA] text-[#714B67] focus:ring-[#714B67]',
                }
            ),
        }
