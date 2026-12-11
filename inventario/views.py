import csv
import json
import math

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST

from .forms import ProductoForm
from .models import MovimientoInventario, PrediccionDemanda, Producto, Venta
from .predictor import (
    calcular_prediccion_producto,
    recalcular_todas_las_predicciones,
    recalcular_y_guardar_prediccion,
)
from .services import (
    StockInsuficienteError,
    registrar_entrada_inventario,
    registrar_venta_rapida,
)


def _obtener_prediccion_dict(prod: Producto) -> dict:
    pred = prod.ultima_prediccion
    if pred is None:
        res = calcular_prediccion_producto(prod)
        return {
            'beta_0': res.beta_0,
            'beta_1': res.beta_1,
            'mse': res.mse,
            'rmse': res.rmse,
            'r2': res.r2,
            'd_hat': res.d_hat,
            'd_hat_entero': round(res.d_hat),
            'demanda_28d': res.demanda_total_proyectada,
            'demanda_28d_entera': round(res.demanda_total_proyectada),
            'sigma_d': res.sigma_d,
            'ss': res.stock_seguridad,
            'ss_entero': math.ceil(res.stock_seguridad),
            'rop': res.punto_reorden,
            'rop_entero': math.ceil(res.punto_reorden),
            'estado': res.estado_alerta,
        }
    return {
        'beta_0': pred.beta_0,
        'beta_1': pred.beta_1,
        'mse': pred.mse,
        'rmse': pred.rmse,
        'r2': pred.r2,
        'd_hat': pred.demanda_diaria_proyectada,
        'd_hat_entero': round(pred.demanda_diaria_proyectada),
        'demanda_28d': pred.demanda_total_proyectada,
        'demanda_28d_entera': round(pred.demanda_total_proyectada),
        'sigma_d': pred.desviacion_std_diaria,
        'ss': pred.stock_seguridad,
        'ss_entero': math.ceil(pred.stock_seguridad),
        'rop': pred.punto_reorden,
        'rop_entero': math.ceil(pred.punto_reorden),
        'estado': pred.estado_alerta,
    }


def _serializar_resultado(res) -> dict:
    return {
        'producto': {
            'id': res.producto.id,
            'sku': res.producto.sku,
            'nombre': res.producto.nombre,
            'stock_actual': res.producto.stock_actual,
            'lead_time_dias': res.producto.lead_time_dias,
            'nivel_servicio_z': res.producto.nivel_servicio_z,
        },
        'fechas_historicas': [f.strftime('%d/%m') for f in res.fechas_historicas],
        'demanda_historica': res.demanda_historica,
        'y_hat_historico': res.y_hat_historico,
        'fechas_futuras': [f.strftime('%d/%m') for f in res.fechas_futuras],
        'y_hat_futuro': res.y_hat_futuro,
        'metricas': {
            'beta_0': round(res.beta_0, 4),
            'beta_1': round(res.beta_1, 4),
            'mse': round(res.mse, 4),
            'rmse': round(res.rmse, 4),
            'r2': round(res.r2, 4),
            'sigma_d': round(res.sigma_d, 4),
            'd_hat': round(res.d_hat, 4),
            'd_hat_entero': round(res.d_hat),
            'demanda_total_proyectada': round(res.demanda_total_proyectada, 2),
            'demanda_total_entera': round(res.demanda_total_proyectada),
            'stock_seguridad': round(res.stock_seguridad, 2),
            'stock_seguridad_entero': math.ceil(res.stock_seguridad),
            'punto_reorden': round(res.punto_reorden, 2),
            'punto_reorden_entero': math.ceil(res.punto_reorden),
            'estado_alerta': res.estado_alerta,
        },
    }


@login_required
def dashboard(request):
    """Renderiza el tablero principal ERP con KPIs, alertas y modelos IA."""
    productos = list(Producto.objects.filter(activo=True).order_by('sku'))

    filas_inventario = []
    resumen = {
        'total_productos': len(productos),
        'stock_total': 0,
        'alertas_reorden': 0,
        'alertas_criticas': 0,
        'demanda_28d_total': 0,
    }

    for prod in productos:
        pred_data = _obtener_prediccion_dict(prod)
        resumen['stock_total'] += prod.stock_actual
        resumen['demanda_28d_total'] += pred_data['demanda_28d_entera']
        if pred_data['estado'] == PrediccionDemanda.ESTADO_REORDEN:
            resumen['alertas_reorden'] += 1
        elif pred_data['estado'] == PrediccionDemanda.ESTADO_CRITICO:
            resumen['alertas_criticas'] += 1

        filas_inventario.append({'producto': prod, 'prediccion': pred_data})

    producto_activo_id = request.GET.get('producto_id')
    producto_activo = None
    if producto_activo_id and producto_activo_id.isdigit():
        producto_activo = Producto.objects.filter(pk=int(producto_activo_id), activo=True).first()
    if producto_activo is None and productos:
        producto_activo = productos[0]

    detalle_inicial = (
        _serializar_resultado(calcular_prediccion_producto(producto_activo))
        if producto_activo is not None
        else None
    )

    comparativa_inventario = {
        'labels': [f'{fila["producto"].sku}' for fila in filas_inventario],
        'nombres': [fila['producto'].nombre for fila in filas_inventario],
        'stock': [fila['producto'].stock_actual for fila in filas_inventario],
        'rop': [fila['prediccion']['rop_entero'] for fila in filas_inventario],
        'ss': [fila['prediccion']['ss_entero'] for fila in filas_inventario],
    }

    ultimas_ventas = Venta.objects.prefetch_related('detalles__producto').order_by('-fecha', '-id')[:8]
    ultimos_movimientos = MovimientoInventario.objects.select_related('producto').order_by('-fecha', '-id')[:8]

    context = {
        'nav_active': 'dashboard',
        'filas_inventario': filas_inventario,
        'productos': productos,
        'resumen': resumen,
        'producto_activo': producto_activo,
        'detalle_inicial_json': json.dumps(detalle_inicial),
        'comparativa_json': json.dumps(comparativa_inventario),
        'ultimas_ventas': ultimas_ventas,
        'ultimos_movimientos': ultimos_movimientos,
    }
    return render(request, 'inventario/dashboard.html', context)


@login_required
def productos_list(request):
    """Lista operativa de productos con búsqueda, creación, edición y estado predictivo."""
    query = request.GET.get('q', '').strip()
    productos_qs = Producto.objects.all().order_by('sku')
    if query:
        productos_qs = productos_qs.filter(
            Q(sku__icontains=query) | Q(nombre__icontains=query) | Q(categoria__icontains=query)
        )

    filas = []
    for prod in productos_qs:
        filas.append({'producto': prod, 'prediccion': _obtener_prediccion_dict(prod)})

    return render(
        request,
        'inventario/productos_list.html',
        {
            'nav_active': 'productos',
            'filas': filas,
            'query': query,
        },
    )


@login_required
def producto_create(request):
    """Crea un nuevo producto y calcula su predicción inicial."""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            if producto.stock_actual > 0:
                MovimientoInventario.objects.create(
                    producto=producto,
                    tipo=MovimientoInventario.TIPO_ENTRADA,
                    cantidad=producto.stock_actual,
                    stock_anterior=0,
                    stock_nuevo=producto.stock_actual,
                    motivo='Alta inicial de producto en catálogo',
                    fecha=timezone.now(),
                )
            recalcular_y_guardar_prediccion(producto)
            messages.success(request, f'Producto {producto.sku} creado correctamente.')
            return redirect('productos_list')
    else:
        form = ProductoForm()

    return render(
        request,
        'inventario/producto_form.html',
        {
            'nav_active': 'productos',
            'form': form,
            'titulo': 'Nuevo Producto',
            'es_edicion': False,
        },
    )


@login_required
def producto_edit(request, pk: int):
    """Edita un producto existente y recalcula sus umbrales SS y ROP."""
    producto = get_object_or_404(Producto, pk=pk)
    stock_previo = producto.stock_actual

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            actualizado = form.save()
            if actualizado.stock_actual != stock_previo:
                MovimientoInventario.objects.create(
                    producto=actualizado,
                    tipo=MovimientoInventario.TIPO_AJUSTE,
                    cantidad=abs(actualizado.stock_actual - stock_previo),
                    stock_anterior=stock_previo,
                    stock_nuevo=actualizado.stock_actual,
                    motivo='Ajuste manual desde ficha de producto',
                    fecha=timezone.now(),
                )
            recalcular_y_guardar_prediccion(actualizado)
            messages.success(request, f'Producto {actualizado.sku} actualizado y modelo recalculado.')
            return redirect('productos_list')
    else:
        form = ProductoForm(instance=producto)

    return render(
        request,
        'inventario/producto_form.html',
        {
            'nav_active': 'productos',
            'form': form,
            'producto': producto,
            'titulo': f'Editar {producto.sku}',
            'es_edicion': True,
        },
    )


@login_required
@require_POST
def producto_delete(request, pk: int):
    """Elimina un producto si no tiene ventas asociadas o lo desactiva para conservar historial."""
    producto = get_object_or_404(Producto, pk=pk)
    sku = producto.sku
    try:
        producto.delete()
        messages.success(request, f'Producto {sku} eliminado del catálogo.')
    except ProtectedError:
        producto.activo = False
        producto.save(update_fields=['activo'])
        messages.warning(
            request,
            f'Producto {sku} tiene ventas registradas y fue marcado como inactivo para conservar la auditoría.',
        )
    return redirect('productos_list')


@login_required
def ventas_list(request):
    """Historial completo de ventas con búsqueda, paginación y registro rápido."""
    query = request.GET.get('q', '').strip()
    ventas_qs = Venta.objects.prefetch_related('detalles__producto').order_by('-fecha', '-id')
    if query:
        ventas_qs = ventas_qs.filter(
            Q(codigo__icontains=query)
            | Q(cliente__icontains=query)
            | Q(detalles__producto__sku__icontains=query)
        ).distinct()

    paginator = Paginator(ventas_qs, 15)
    page_obj = paginator.get_page(request.GET.get('page'))
    productos = Producto.objects.filter(activo=True).order_by('sku')

    return render(
        request,
        'inventario/ventas_list.html',
        {
            'nav_active': 'ventas',
            'page_obj': page_obj,
            'productos': productos,
            'query': query,
        },
    )


@login_required
def venta_detail(request, pk: int):
    """Muestra la orden/comprobante de venta con sus líneas de detalle."""
    venta = get_object_or_404(Venta.objects.prefetch_related('detalles__producto'), pk=pk)
    return render(
        request,
        'inventario/venta_detail.html',
        {
            'nav_active': 'ventas',
            'venta': venta,
        },
    )


@login_required
def movimientos_list(request):
    """Kardex completo de entradas, salidas y ajustes de inventario con filtros."""
    producto_id = request.GET.get('producto_id', '').strip()
    tipo = request.GET.get('tipo', '').strip()

    movs_qs = MovimientoInventario.objects.select_related('producto').order_by('-fecha', '-id')
    if producto_id.isdigit():
        movs_qs = movs_qs.filter(producto_id=int(producto_id))
    if tipo in (
        MovimientoInventario.TIPO_ENTRADA,
        MovimientoInventario.TIPO_SALIDA,
        MovimientoInventario.TIPO_AJUSTE,
    ):
        movs_qs = movs_qs.filter(tipo=tipo)

    paginator = Paginator(movs_qs, 20)
    page_obj = paginator.get_page(request.GET.get('page'))
    productos = Producto.objects.order_by('sku')

    return render(
        request,
        'inventario/movimientos_list.html',
        {
            'nav_active': 'movimientos',
            'page_obj': page_obj,
            'productos': productos,
            'filtro_producto': producto_id,
            'filtro_tipo': tipo,
        },
    )


@login_required
def predicciones_list(request):
    """Vista comparativa de ecuaciones, métricas estadísticas y exportación CSV."""
    productos = list(Producto.objects.filter(activo=True).order_by('sku'))
    filas = [{'producto': prod, 'prediccion': _obtener_prediccion_dict(prod)} for prod in productos]
    historial = PrediccionDemanda.objects.select_related('producto').order_by('-fecha_calculo', '-id')[:15]

    return render(
        request,
        'inventario/predicciones_list.html',
        {
            'nav_active': 'predicciones',
            'filas': filas,
            'historial': historial,
        },
    )


@login_required
@require_GET
def exportar_predicciones_csv(request):
    """Exporta en CSV los indicadores predictivos, SS, ROP y estado actual de inventario."""
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="predicciones_inventario_ia.csv"'
    response.write('\ufeff')

    writer = csv.writer(response)
    writer.writerow(
        [
            'SKU',
            'Producto',
            'Categoria',
            'Stock Actual',
            'Lead Time (dias)',
            'Beta_0',
            'Beta_1',
            'R2',
            'MSE',
            'RMSE',
            'Demanda Diaria Proy',
            'Demanda 28 dias',
            'Sigma_d',
            'Stock Seguridad (SS)',
            'Punto Reorden (ROP)',
            'Estado Alerta',
        ]
    )

    for prod in Producto.objects.filter(activo=True).order_by('sku'):
        p = _obtener_prediccion_dict(prod)
        writer.writerow(
            [
                prod.sku,
                prod.nombre,
                prod.categoria,
                prod.stock_actual,
                prod.lead_time_dias,
                f'{p["beta_0"]:.4f}',
                f'{p["beta_1"]:.6f}',
                f'{p["r2"]:.4f}',
                f'{p["mse"]:.4f}',
                f'{p["rmse"]:.4f}',
                f'{p["d_hat"]:.4f}',
                f'{p["demanda_28d"]:.2f}',
                f'{p["sigma_d"]:.4f}',
                f'{p["ss"]:.2f}',
                f'{p["rop"]:.2f}',
                p['estado'],
            ]
        )
    return response


@login_required
@require_GET
def api_prediccion_producto(request, pk: int):
    """Devuelve en formato JSON las series y métricas predictivas de un producto."""
    producto = get_object_or_404(Producto, pk=pk, activo=True)
    resultado = calcular_prediccion_producto(producto)
    return JsonResponse(_serializar_resultado(resultado))


def _safe_next_url(request, fallback_name: str, producto_id=None) -> str:
    next_url = request.POST.get('next', '').strip()
    if next_url.startswith('/') and not next_url.startswith('//'):
        return next_url
    if producto_id and str(producto_id).isdigit() and fallback_name == 'dashboard':
        return f'/?producto_id={producto_id}'
    return fallback_name


@login_required
@require_POST
def registrar_venta_view(request):
    """Procesa el formulario de venta rápida y recalcula las proyecciones en tiempo real."""
    producto_id = request.POST.get('producto_id')
    cantidad_raw = request.POST.get('cantidad', '0')
    cliente = request.POST.get('cliente', 'Cliente Mostrador')

    try:
        cantidad = int(cantidad_raw)
        venta = registrar_venta_rapida(
            producto_id=int(producto_id),
            cantidad=cantidad,
            cliente=cliente,
        )
        messages.success(
            request,
            f'Venta {venta.codigo} registrada por Bs {venta.total:.2f}. Predicción e indicadores recalculados.',
        )
    except (ValueError, TypeError, StockInsuficienteError, Producto.DoesNotExist) as exc:
        messages.error(request, f'No se pudo registrar la venta: {exc}')

    destino = _safe_next_url(request, 'dashboard', producto_id=producto_id)
    return redirect(destino)


@login_required
@require_POST
def registrar_entrada_view(request):
    """Procesa el formulario de reposición de stock y recalcula el estado de alerta."""
    producto_id = request.POST.get('producto_id')
    cantidad_raw = request.POST.get('cantidad', '0')
    motivo = request.POST.get('motivo', 'Reposición de proveedor')

    try:
        cantidad = int(cantidad_raw)
        mov = registrar_entrada_inventario(
            producto_id=int(producto_id),
            cantidad=cantidad,
            motivo=motivo,
        )
        messages.success(
            request,
            f'Ingreso de {mov.cantidad} unidades registrado para {mov.producto.sku}. Stock actual: {mov.stock_nuevo}.',
        )
    except (ValueError, TypeError, Producto.DoesNotExist) as exc:
        messages.error(request, f'No se pudo registrar el ingreso: {exc}')

    destino = _safe_next_url(request, 'dashboard', producto_id=producto_id)
    return redirect(destino)


@login_required
@require_POST
def recalcular_todo_view(request):
    """Recalcula el modelo de regresión lineal y ROP para todos los productos."""
    predicciones = recalcular_todas_las_predicciones()
    messages.success(
        request,
        f'Se recalcularon las proyecciones de {len(predicciones)} productos con Scikit-learn.',
    )
    destino = _safe_next_url(request, 'dashboard')
    return redirect(destino)
