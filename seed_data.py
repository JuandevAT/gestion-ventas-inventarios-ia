"""Script de carga inicial con 12 semanas (84 días) de ventas simuladas para 5 productos."""

from datetime import datetime, time, timedelta
from decimal import Decimal
import os

import django
import numpy as np


def configurar_django():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    django.setup()


def poblar_datos():
    from django.db import transaction
    from django.utils import timezone

    from inventario.models import (
        DetalleVenta,
        MovimientoInventario,
        PrediccionDemanda,
        Producto,
        Venta,
    )
    from inventario.predictor import (
        calcular_prediccion_producto,
        recalcular_y_guardar_prediccion,
    )

    rng = np.random.default_rng(42)
    hoy = timezone.localdate()
    dias_totales = 84
    fecha_inicio = hoy - timedelta(days=dias_totales - 1)

    catalogo = [
        {
            'sku': 'TPV-001',
            'nombre': 'Terminal Punto de Venta Touch POS-15"',
            'categoria': 'Terminales POS',
            'precio_unitario': Decimal('2850.00'),
            'lead_time_dias': 6,
            'nivel_servicio_z': 1.65,
            'base': 3.2,
            'pendiente': 0.055,
            'ruido': 0.85,
            'factor_stock': 1.45,
        },
        {
            'sku': 'IMP-002',
            'nombre': 'Impresora Térmica de Tickets 80mm USB/LAN',
            'categoria': 'Periféricos POS',
            'precio_unitario': Decimal('780.00'),
            'lead_time_dias': 5,
            'nivel_servicio_z': 1.65,
            'base': 5.0,
            'pendiente': 0.085,
            'ruido': 1.15,
            'factor_stock': 0.82,
        },
        {
            'sku': 'LEC-003',
            'nombre': 'Lector de Código de Barras Láser 2D Inalámbrico',
            'categoria': 'Escáneres',
            'precio_unitario': Decimal('420.00'),
            'lead_time_dias': 4,
            'nivel_servicio_z': 1.65,
            'base': 4.5,
            'pendiente': 0.045,
            'ruido': 1.05,
            'factor_stock': 0.40,
        },
        {
            'sku': 'CAJ-004',
            'nombre': 'Gaveta Metálica Portamonedas 5 Compartimentos',
            'categoria': 'Accesorios POS',
            'precio_unitario': Decimal('390.00'),
            'lead_time_dias': 7,
            'nivel_servicio_z': 1.65,
            'base': 2.5,
            'pendiente': 0.025,
            'ruido': 0.70,
            'factor_stock': 1.60,
        },
        {
            'sku': 'PAP-005',
            'nombre': 'Caja de Rollos Papel Térmico 80x80mm (50 uds)',
            'categoria': 'Insumos',
            'precio_unitario': Decimal('240.00'),
            'lead_time_dias': 3,
            'nivel_servicio_z': 1.65,
            'base': 8.5,
            'pendiente': 0.110,
            'ruido': 1.40,
            'factor_stock': 0.78,
        },
    ]

    with transaction.atomic():
        DetalleVenta.objects.all().delete()
        Venta.objects.all().delete()
        MovimientoInventario.objects.all().delete()
        PrediccionDemanda.objects.all().delete()
        Producto.objects.all().delete()

        productos_creados = []
        ventas_por_dia = {}

        for item in catalogo:
            producto = Producto.objects.create(
                sku=item['sku'],
                nombre=item['nombre'],
                categoria=item['categoria'],
                precio_unitario=item['precio_unitario'],
                stock_actual=500,
                lead_time_dias=item['lead_time_dias'],
                nivel_servicio_z=item['nivel_servicio_z'],
                activo=True,
            )
            productos_creados.append((producto, item))

            total_vendido = 0
            serie_diaria = []
            for d in range(dias_totales):
                x = d + 1
                media_esperada = item['base'] + item['pendiente'] * x
                ruido = rng.normal(0.0, item['ruido'])
                # Ligero refuerzo de demanda en fines de semana comerciales
                dia_fecha = fecha_inicio + timedelta(days=d)
                if dia_fecha.weekday() in (4, 5):
                    media_esperada += 0.7
                cantidad = max(1, int(round(media_esperada + ruido)))
                total_vendido += cantidad
                serie_diaria.append((dia_fecha, cantidad))
                ventas_por_dia.setdefault(dia_fecha, []).append((producto, cantidad))

            # Stock inicial amplio que cubra el historial y deje un saldo objetivo
            stock_inicial = total_vendido + 100
            MovimientoInventario.objects.create(
                producto=producto,
                tipo=MovimientoInventario.TIPO_ENTRADA,
                cantidad=stock_inicial,
                stock_anterior=0,
                stock_nuevo=stock_inicial,
                motivo='Inventario inicial de trimestre',
                fecha=timezone.make_aware(datetime.combine(fecha_inicio, time(8, 0))),
            )

        # Registrar las ventas agrupadas por día para simular operaciones reales
        secuencia = 1
        saldos = {
            prod.id: MovimientoInventario.objects.get(
                producto=prod, tipo=MovimientoInventario.TIPO_ENTRADA
            ).stock_nuevo
            for prod, _ in productos_creados
        }

        for dia_fecha in sorted(ventas_por_dia.keys()):
            fecha_dt = timezone.make_aware(datetime.combine(dia_fecha, time(16, 30)))
            codigo = f'VTA-{dia_fecha.strftime("%Y%m%d")}-{secuencia:03d}'
            secuencia += 1

            venta = Venta.objects.create(
                codigo=codigo,
                fecha=fecha_dt,
                cliente='Operación Comercial Diaria',
                total=Decimal('0.00'),
                observacion='Consolidado diario de facturación',
            )
            total_venta = Decimal('0.00')
            for producto, cantidad in ventas_por_dia[dia_fecha]:
                subtotal = Decimal(cantidad) * producto.precio_unitario
                DetalleVenta.objects.create(
                    venta=venta,
                    producto=producto,
                    cantidad=cantidad,
                    precio_unitario=producto.precio_unitario,
                    subtotal=subtotal,
                )
                total_venta += subtotal

                stock_ant = saldos[producto.id]
                stock_nvo = stock_ant - cantidad
                saldos[producto.id] = stock_nvo
                MovimientoInventario.objects.create(
                    producto=producto,
                    tipo=MovimientoInventario.TIPO_SALIDA,
                    cantidad=cantidad,
                    stock_anterior=stock_ant,
                    stock_nuevo=stock_nvo,
                    motivo=f'Salida por venta {codigo}',
                    fecha=fecha_dt,
                )

            venta.total = total_venta
            venta.save(update_fields=['total'])

        # Calibrar stock final en función del ROP real para mostrar los 3 estados de alerta
        for producto, item in productos_creados:
            res_preliminar = calcular_prediccion_producto(producto)
            if item['factor_stock'] < 0.5:
                # Estado Crítico: por debajo del Stock de Seguridad
                stock_objetivo = max(2, int(round(res_preliminar.stock_seguridad * 0.65)))
            elif item['factor_stock'] < 1.0:
                # Estado En Punto de Reorden: entre SS y ROP
                punto_medio = (res_preliminar.stock_seguridad + res_preliminar.punto_reorden) / 2.0
                stock_objetivo = max(int(res_preliminar.stock_seguridad) + 1, int(round(punto_medio)))
            else:
                # Estado Óptimo: claramente por encima del ROP
                stock_objetivo = int(round(res_preliminar.punto_reorden * item['factor_stock']))

            saldo_actual = saldos[producto.id]
            diferencia = stock_objetivo - saldo_actual
            if diferencia != 0:
                MovimientoInventario.objects.create(
                    producto=producto,
                    tipo=MovimientoInventario.TIPO_AJUSTE,
                    cantidad=abs(diferencia),
                    stock_anterior=saldo_actual,
                    stock_nuevo=stock_objetivo,
                    motivo='Calibración de inventario físico al cierre',
                    fecha=timezone.now(),
                )
            producto.stock_actual = stock_objetivo
            producto.save(update_fields=['stock_actual'])
            recalcular_y_guardar_prediccion(producto)


if __name__ == '__main__':
    configurar_django()
    poblar_datos()
    from inventario.models import PrediccionDemanda, Producto

    print('=== Base de datos poblada correctamente ===')
    for prod in Producto.objects.order_by('sku'):
        pred = prod.ultima_prediccion
        print(
            f'{prod.sku} | Stock={prod.stock_actual:3d} | '
            f'b0={pred.beta_0:6.3f} b1={pred.beta_1:6.4f} | '
            f'R2={pred.r2:.3f} RMSE={pred.rmse:.2f} | '
            f'SS={pred.stock_seguridad:5.2f} ROP={pred.punto_reorden:5.2f} | '
            f'Estado={pred.estado_alerta}'
        )
