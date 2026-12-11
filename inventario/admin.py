from django.contrib import admin

from .models import (
    DetalleVenta,
    MovimientoInventario,
    PrediccionDemanda,
    Producto,
    Venta,
)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('sku', 'nombre', 'categoria', 'precio_unitario', 'stock_actual', 'lead_time_dias', 'activo')
    search_fields = ('sku', 'nombre', 'categoria')
    list_filter = ('categoria', 'activo')


class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 0


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'fecha', 'cliente', 'total')
    search_fields = ('codigo', 'cliente')
    inlines = [DetalleVentaInline]


@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'producto', 'tipo', 'cantidad', 'stock_anterior', 'stock_nuevo', 'motivo')
    list_filter = ('tipo', 'producto')


@admin.register(PrediccionDemanda)
class PrediccionDemandaAdmin(admin.ModelAdmin):
    list_display = (
        'producto',
        'fecha_calculo',
        'beta_0',
        'beta_1',
        'r2',
        'rmse',
        'stock_seguridad',
        'punto_reorden',
        'estado_alerta',
    )
    list_filter = ('estado_alerta', 'producto')
