from decimal import Decimal
import uuid

from django.db import transaction
from django.utils import timezone

from .models import DetalleVenta, MovimientoInventario, Producto, Venta
from .predictor import recalcular_y_guardar_prediccion


class StockInsuficienteError(ValueError):
    """Se lanza cuando la cantidad solicitada supera el stock disponible."""


@transaction.atomic
def registrar_venta_rapida(
    producto_id: int,
    cantidad: int,
    cliente: str = 'Cliente Mostrador',
    observacion: str = '',
) -> Venta:
    """Registra una venta, descuenta inventario, guarda el movimiento y recalcula la predicción."""
    if cantidad <= 0:
        raise ValueError('La cantidad vendida debe ser mayor a cero.')

    producto = Producto.objects.select_for_update().get(pk=producto_id)
    if producto.stock_actual < cantidad:
        raise StockInsuficienteError(
            f'Stock insuficiente para {producto.nombre}. Disponible: {producto.stock_actual}.'
        )

    stock_anterior = producto.stock_actual
    stock_nuevo = stock_anterior - cantidad
    producto.stock_actual = stock_nuevo
    producto.save(update_fields=['stock_actual'])

    codigo_venta = f'VTA-{timezone.now().strftime("%Y%m%d%H%M%S")}-{uuid.uuid4().hex[:4].upper()}'
    subtotal = Decimal(cantidad) * producto.precio_unitario

    venta = Venta.objects.create(
        codigo=codigo_venta,
        fecha=timezone.now(),
        cliente=cliente.strip() or 'Cliente Mostrador',
        total=subtotal,
        observacion=observacion.strip(),
    )

    DetalleVenta.objects.create(
        venta=venta,
        producto=producto,
        cantidad=cantidad,
        precio_unitario=producto.precio_unitario,
        subtotal=subtotal,
    )

    MovimientoInventario.objects.create(
        producto=producto,
        tipo=MovimientoInventario.TIPO_SALIDA,
        cantidad=cantidad,
        stock_anterior=stock_anterior,
        stock_nuevo=stock_nuevo,
        motivo=f'Salida por venta {codigo_venta}',
        fecha=venta.fecha,
    )

    recalcular_y_guardar_prediccion(producto)
    return venta


@transaction.atomic
def registrar_entrada_inventario(
    producto_id: int,
    cantidad: int,
    motivo: str = 'Reposición de proveedor',
) -> MovimientoInventario:
    """Registra un ingreso de mercadería y recalcula el estado de alerta del producto."""
    if cantidad <= 0:
        raise ValueError('La cantidad ingresada debe ser mayor a cero.')

    producto = Producto.objects.select_for_update().get(pk=producto_id)
    stock_anterior = producto.stock_actual
    stock_nuevo = stock_anterior + cantidad
    producto.stock_actual = stock_nuevo
    producto.save(update_fields=['stock_actual'])

    movimiento = MovimientoInventario.objects.create(
        producto=producto,
        tipo=MovimientoInventario.TIPO_ENTRADA,
        cantidad=cantidad,
        stock_anterior=stock_anterior,
        stock_nuevo=stock_nuevo,
        motivo=motivo.strip() or 'Reposición de proveedor',
        fecha=timezone.now(),
    )

    recalcular_y_guardar_prediccion(producto)
    return movimiento
