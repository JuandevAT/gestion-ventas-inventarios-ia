from datetime import datetime, time, timedelta
from decimal import Decimal

import numpy as np
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import DetalleVenta, MovimientoInventario, PrediccionDemanda, Producto, Venta
from .predictor import (
    calcular_prediccion_producto,
    clasificar_estado_inventario,
    recalcular_y_guardar_prediccion,
)
from .services import (
    StockInsuficienteError,
    registrar_entrada_inventario,
    registrar_venta_rapida,
)

User = get_user_model()


class PredictorMatematicoTests(TestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            sku='TEST-01',
            nombre='Terminal POS Prueba',
            categoria='Terminales POS',
            precio_unitario=Decimal('1000.00'),
            stock_actual=50,
            lead_time_dias=4,
            nivel_servicio_z=1.65,
        )
        hoy = timezone.localdate()
        fecha_inicio = hoy - timedelta(days=9)
        for idx in range(10):
            dia = fecha_inicio + timedelta(days=idx)
            cantidad = 2 + (idx + 1)
            venta = Venta.objects.create(
                codigo=f'V-TEST-{idx}',
                fecha=timezone.make_aware(datetime.combine(dia, time(12, 0))),
                total=Decimal(cantidad) * self.producto.precio_unitario,
            )
            DetalleVenta.objects.create(
                venta=venta,
                producto=self.producto,
                cantidad=cantidad,
                precio_unitario=self.producto.precio_unitario,
                subtotal=venta.total,
            )

    def test_regresion_lineal_exacta_e_indicadores(self):
        res = calcular_prediccion_producto(
            self.producto, dias_analizados=10, horizonte_dias=4
        )
        self.assertAlmostEqual(res.beta_1, 1.0, places=5)
        self.assertAlmostEqual(res.beta_0, 2.0, places=5)
        self.assertAlmostEqual(res.mse, 0.0, places=5)
        self.assertAlmostEqual(res.rmse, 0.0, places=5)
        self.assertAlmostEqual(res.r2, 1.0, places=5)
        self.assertAlmostEqual(res.d_hat, 14.5, places=4)
        self.assertAlmostEqual(res.demanda_total_proyectada, 58.0, places=4)

        y_obs = np.arange(3, 13, dtype=float)
        sigma_esperada = float(np.std(y_obs, ddof=1))
        ss_esperado = 1.65 * sigma_esperada * np.sqrt(4)
        rop_esperado = (14.5 * 4) + ss_esperado

        self.assertAlmostEqual(res.sigma_d, sigma_esperada, places=4)
        self.assertAlmostEqual(res.stock_seguridad, ss_esperado, places=4)
        self.assertAlmostEqual(res.punto_reorden, rop_esperado, places=4)

    def test_clasificacion_estados_alerta(self):
        self.assertEqual(
            clasificar_estado_inventario(stock_actual=100, stock_seguridad=10.0, punto_reorden=40.0),
            PrediccionDemanda.ESTADO_OPTIMO,
        )
        self.assertEqual(
            clasificar_estado_inventario(stock_actual=40, stock_seguridad=10.0, punto_reorden=40.0),
            PrediccionDemanda.ESTADO_REORDEN,
        )
        self.assertEqual(
            clasificar_estado_inventario(stock_actual=10, stock_seguridad=10.0, punto_reorden=40.0),
            PrediccionDemanda.ESTADO_CRITICO,
        )
        self.assertEqual(
            clasificar_estado_inventario(stock_actual=0, stock_seguridad=10.0, punto_reorden=40.0),
            PrediccionDemanda.ESTADO_CRITICO,
        )


class OperacionesYAutenticacionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='operador',
            password='PasswordTest2026!',
        )
        self.producto = Producto.objects.create(
            sku='POS-100',
            nombre='Impresora Térmica Prueba',
            categoria='Periféricos',
            precio_unitario=Decimal('500.00'),
            stock_actual=30,
            lead_time_dias=5,
            nivel_servicio_z=1.65,
        )
        recalcular_y_guardar_prediccion(self.producto)

    def test_rutas_requieren_autenticacion_y_usan_login_django(self):
        resp_anon = self.client.get(reverse('dashboard'))
        self.assertEqual(resp_anon.status_code, 302)
        self.assertIn('/accounts/login/', resp_anon.url)

        resp_login = self.client.get(reverse('login'))
        self.assertEqual(resp_login.status_code, 200)
        self.assertContains(resp_login, 'id="login-form"')

        logged_in = self.client.login(username='operador', password='PasswordTest2026!')
        self.assertTrue(logged_in)
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 200)

    def test_venta_rapida_descuenta_stock_y_recalcula(self):
        pred_inicial = self.producto.predicciones.count()
        venta = registrar_venta_rapida(self.producto.id, cantidad=4, cliente='Cliente A')

        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock_actual, 26)
        self.assertEqual(venta.total, Decimal('2000.00'))
        self.assertEqual(MovimientoInventario.objects.filter(producto=self.producto).count(), 1)
        self.assertEqual(self.producto.predicciones.count(), pred_inicial + 1)

    def test_venta_con_stock_insuficiente_lanza_error(self):
        with self.assertRaises(StockInsuficienteError):
            registrar_venta_rapida(self.producto.id, cantidad=999)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock_actual, 30)

    def test_entrada_inventario_incrementa_stock(self):
        registrar_entrada_inventario(self.producto.id, cantidad=15, motivo='Compra')
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock_actual, 45)

    def test_modulos_erp_completamente_operativos(self):
        self.client.force_login(self.user)

        for url_name in (
            'dashboard',
            'productos_list',
            'producto_create',
            'ventas_list',
            'movimientos_list',
            'predicciones_list',
            'exportar_predicciones_csv',
        ):
            resp = self.client.get(reverse(url_name))
            self.assertEqual(resp.status_code, 200, f'Fallo en {url_name}')

        # Crear nuevo producto desde formulario
        resp_create = self.client.post(
            reverse('producto_create'),
            {
                'sku': 'POS-200',
                'nombre': 'Gaveta Nueva',
                'categoria': 'Accesorios',
                'precio_unitario': '350.00',
                'stock_actual': 20,
                'lead_time_dias': 4,
                'nivel_servicio_z': 1.65,
                'activo': True,
            },
        )
        self.assertEqual(resp_create.status_code, 302)
        nuevo_prod = Producto.objects.get(sku='POS-200')

        # Editar producto
        resp_edit = self.client.post(
            reverse('producto_edit', args=[nuevo_prod.id]),
            {
                'sku': 'POS-200',
                'nombre': 'Gaveta Editada',
                'categoria': 'Accesorios',
                'precio_unitario': '380.00',
                'stock_actual': 25,
                'lead_time_dias': 4,
                'nivel_servicio_z': 1.65,
                'activo': True,
            },
        )
        self.assertEqual(resp_edit.status_code, 302)
        nuevo_prod.refresh_from_db()
        self.assertEqual(nuevo_prod.nombre, 'Gaveta Editada')

        # Registrar venta web y verificar detalle de venta
        resp_post_venta = self.client.post(
            reverse('registrar_venta'),
            {'producto_id': self.producto.id, 'cantidad': 2, 'cliente': 'Web Test'},
        )
        self.assertEqual(resp_post_venta.status_code, 302)
        venta = Venta.objects.latest('id')
        self.assertEqual(
            self.client.get(reverse('venta_detail', args=[venta.id])).status_code,
            200,
        )

        # Eliminar producto sin ventas
        resp_del = self.client.post(reverse('producto_delete', args=[nuevo_prod.id]))
        self.assertEqual(resp_del.status_code, 302)
        self.assertFalse(Producto.objects.filter(pk=nuevo_prod.id).exists())

        # API JSON
        resp_api = self.client.get(
            reverse('api_prediccion_producto', args=[self.producto.id])
        )
        self.assertEqual(resp_api.status_code, 200)
        self.assertIn('punto_reorden', resp_api.json()['metricas'])

    def test_eliminar_producto_con_ventas_lo_desactiva_y_filtros_kardex(self):
        self.client.force_login(self.user)
        registrar_venta_rapida(self.producto.id, cantidad=2, cliente='Auditoria')
        registrar_entrada_inventario(self.producto.id, cantidad=5, motivo='Reposicion')

        # Producto con ventas: ProtectedError debe marcarlo inactivo sin borrarlo
        resp_del = self.client.post(reverse('producto_delete', args=[self.producto.id]))
        self.assertEqual(resp_del.status_code, 302)
        self.producto.refresh_from_db()
        self.assertFalse(self.producto.activo)

        # Filtros en movimientos_list
        resp_mov_ent = self.client.get(
            reverse('movimientos_list'),
            {'producto_id': self.producto.id, 'tipo': MovimientoInventario.TIPO_ENTRADA},
        )
        self.assertEqual(resp_mov_ent.status_code, 200)
        self.assertContains(resp_mov_ent, 'Reposicion')

        resp_mov_sal = self.client.get(
            reverse('movimientos_list'),
            {'producto_id': self.producto.id, 'tipo': MovimientoInventario.TIPO_SALIDA},
        )
        self.assertEqual(resp_mov_sal.status_code, 200)
        self.assertContains(resp_mov_sal, 'Salida por venta')

    def test_producto_sin_ventas_y_stock_cero_estado_critico(self):
        self.client.force_login(self.user)
        resp_create = self.client.post(
            reverse('producto_create'),
            {
                'sku': 'ZERO-01',
                'nombre': 'Equipo Sin Historial',
                'categoria': 'Equipos',
                'precio_unitario': '250.00',
                'stock_actual': 0,
                'lead_time_dias': 3,
                'nivel_servicio_z': 1.65,
                'activo': True,
            },
        )
        self.assertEqual(resp_create.status_code, 302)
        prod_zero = Producto.objects.get(sku='ZERO-01')
        self.assertEqual(prod_zero.ultima_prediccion.estado_alerta, PrediccionDemanda.ESTADO_CRITICO)
        resp_api = self.client.get(reverse('api_prediccion_producto', args=[prod_zero.id]))
        self.assertEqual(resp_api.status_code, 200)
        self.assertEqual(resp_api.json()['metricas']['d_hat'], 0.0)
