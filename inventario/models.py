from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Producto(models.Model):
    """Representa un artículo comercializable dentro del catálogo de inventario."""

    sku = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=120)
    categoria = models.CharField(max_length=80)
    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
    )
    stock_actual = models.PositiveIntegerField(default=0)
    lead_time_dias = models.PositiveIntegerField(
        default=5,
        validators=[MinValueValidator(1)],
        help_text='Tiempo de entrega o reposición del proveedor en días (L).',
    )
    nivel_servicio_z = models.FloatField(
        default=1.65,
        validators=[MinValueValidator(0.0)],
        help_text='Factor estadístico Z del nivel de servicio deseado.',
    )
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['sku']
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self) -> str:
        return f'{self.sku} - {self.nombre}'

    @property
    def ultima_prediccion(self):
        return self.predicciones.order_by('-fecha_calculo', '-id').first()


class Venta(models.Model):
    """Registra la cabecera de una transacción comercial de venta."""

    codigo = models.CharField(max_length=30, unique=True)
    fecha = models.DateTimeField(default=timezone.now, db_index=True)
    cliente = models.CharField(max_length=120, default='Cliente Mostrador')
    total = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    observacion = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-fecha', '-id']
        verbose_name = 'Venta'
        verbose_name_plural = 'Ventas'

    def __str__(self) -> str:
        return f'{self.codigo} ({self.fecha.strftime("%Y-%m-%d")})'


class DetalleVenta(models.Model):
    """Almacena las líneas de productos incluidas en una venta."""

    venta = models.ForeignKey(Venta, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(
        Producto, related_name='detalles_venta', on_delete=models.PROTECT
    )
    cantidad = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        verbose_name = 'Detalle de Venta'
        verbose_name_plural = 'Detalles de Venta'

    def save(self, *args, **kwargs):
        self.subtotal = Decimal(self.cantidad) * Decimal(self.precio_unitario)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f'{self.venta.codigo} | {self.producto.sku} x {self.cantidad}'


class MovimientoInventario(models.Model):
    """Mantiene la trazabilidad histórica de entradas, salidas y ajustes de almacén."""

    TIPO_ENTRADA = 'ENTRADA'
    TIPO_SALIDA = 'SALIDA'
    TIPO_AJUSTE = 'AJUSTE'
    TIPO_CHOICES = [
        (TIPO_ENTRADA, 'Entrada'),
        (TIPO_SALIDA, 'Salida'),
        (TIPO_AJUSTE, 'Ajuste'),
    ]

    producto = models.ForeignKey(
        Producto, related_name='movimientos', on_delete=models.CASCADE
    )
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    cantidad = models.IntegerField()
    stock_anterior = models.IntegerField()
    stock_nuevo = models.IntegerField()
    motivo = models.CharField(max_length=200)
    fecha = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        ordering = ['-fecha', '-id']
        verbose_name = 'Movimiento de Inventario'
        verbose_name_plural = 'Movimientos de Inventario'

    def __str__(self) -> str:
        return f'{self.producto.sku} | {self.tipo} ({self.cantidad})'


class PrediccionDemanda(models.Model):
    """Persiste los parámetros del modelo de regresión lineal e indicadores ROP/SS."""

    ESTADO_OPTIMO = 'Óptimo'
    ESTADO_REORDEN = 'En Punto de Reorden'
    ESTADO_CRITICO = 'Crítico'

    producto = models.ForeignKey(
        Producto, related_name='predicciones', on_delete=models.CASCADE
    )
    fecha_calculo = models.DateTimeField(default=timezone.now, db_index=True)
    dias_analizados = models.PositiveIntegerField(default=84)
    horizonte_dias = models.PositiveIntegerField(default=28)
    beta_0 = models.FloatField()
    beta_1 = models.FloatField()
    mse = models.FloatField()
    rmse = models.FloatField()
    r2 = models.FloatField()
    demanda_diaria_proyectada = models.FloatField()
    demanda_total_proyectada = models.FloatField()
    desviacion_std_diaria = models.FloatField()
    stock_seguridad = models.FloatField()
    punto_reorden = models.FloatField()
    estado_alerta = models.CharField(max_length=30)

    class Meta:
        ordering = ['-fecha_calculo', '-id']
        verbose_name = 'Predicción de Demanda'
        verbose_name_plural = 'Predicciones de Demanda'

    def __str__(self) -> str:
        return f'{self.producto.sku} | ROP={self.punto_reorden:.2f} | {self.estado_alerta}'
